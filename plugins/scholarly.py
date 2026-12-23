"""Emit schema.org data: ScholarlyArticle for publications, Article for Insights.

The publication list is written as reStructuredText containers, and RST cannot
produce a <script> block or a data- attribute. Rather than keep a second copy
of the bibliography in JSON — which would drift from the prose the moment a
paper is added — this plugin reads the page Pelican has already rendered and
derives the structured data from it.

It looks for the markup the page actually uses:

    .pub-group#yYYYY  >  .pub  >  .pub-badge   journal name
                                  .pub-title   article title
                                  .pub-authors author list, comma separated
                                  .pub-cite    citation line, year in (…)
                                  .pub-summary plain-language abstract
                                  .pub-doi     "doi:10.…"

The result lands on the page object as `page.jsonld`, which page.html emits.
scripts/check_build.py asserts that every publication on the page reached the
graph, so a markup change that silently breaks extraction fails the build.

Insights are different: an article's metadata already says everything the
Article node needs, so nothing is scraped. Each Insight gets an Article node
and /insights/ a CollectionPage listing them, and both carry the Person and
Organization nodes they reference so the graph stands on its own.
"""

import json
import logging
import os
import re
from html.parser import HTMLParser

from pelican import signals

logger = logging.getLogger(__name__)

# AUTHOR_FRAGMENT must match the Person @id in R_SITE_GRAPH, or the site graph
# and the publication graph describe two different people.
AUTHOR_NAME = 'Michael T. Wolfinger'
AUTHOR_FRAGMENT = '#michael-t-wolfinger'
AUTHOR_ORCID = 'https://orcid.org/0000-0003-0925-5205'
# The two pages cite him differently; both must resolve to the same node.
AUTHOR_ALIASES = {'Michael T. Wolfinger', 'Wolfinger MT', 'Wolfinger M.T.'}

DOI_RE = re.compile(r'\b10\.\d{4,9}/\S+')
YEAR_RE = re.compile(r'\((\d{4})\)')


class Node:
    """The little of a DOM that this plugin needs."""

    def __init__(self, tag, attrs=None):
        self.tag = tag
        attrs = dict(attrs or ())
        self.classes = set(attrs.get('class', '').split())
        self.id = attrs.get('id', '')
        self.href = attrs.get('href', '')
        self.children = []
        # Document order matters: an emphasised name in the middle of an
        # author list must not end up at the end of it.
        self.parts = []

    def add_text(self, text):
        self.parts.append(text)

    def add_child(self, node):
        self.parts.append(node)
        self.children.append(node)

    def hrefs(self):
        for node in self.walk():
            if node.href:
                yield node.href

    @property
    def text(self):
        """Collapsed text of this node and everything under it, in order."""
        flat = ''.join(part if isinstance(part, str) else part.text
                       for part in self.parts)
        return ' '.join(flat.split())

    def find(self, cls):
        """First descendant carrying `cls`, or None."""
        for node in self.walk():
            if cls in node.classes:
                return node
        return None

    def find_all(self, cls):
        return [node for node in self.walk() if cls in node.classes]

    def walk(self):
        for child in self.children:
            yield child
            yield from child.walk()


class Tree(HTMLParser):
    VOID = {'br', 'img', 'hr', 'meta', 'link', 'input', 'source'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node('root')
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        if tag in self.VOID:
            return
        node = Node(tag, attrs)
        self.stack[-1].add_child(node)
        self.stack.append(node)

    def handle_endtag(self, tag):
        if tag in self.VOID:
            return
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        self.stack[-1].add_text(data)


def text_of(node, *classes):
    """Text of the first of `classes` present, so both page layouts work."""
    for cls in classes:
        found = node.find(cls)
        if found and found.text:
            return found.text
    return ''


def doi_of(pub):
    """DOI from the .pub-doi line, or failing that from a doi.org link."""
    match = DOI_RE.search(text_of(pub, 'pub-doi'))
    if not match:
        for href in pub.hrefs():
            match = re.search(r'doi\.org/(10\.\d{4,9}/\S+)', href)
            if match:
                return match.group(1).rstrip('.,;')
        return ''
    return match.group(0).rstrip('.,;')


def author_node(author_id):
    return {
        '@type': 'Person',
        '@id': author_id,
        'name': AUTHOR_NAME,
        'identifier': AUTHOR_ORCID,
        'sameAs': AUTHOR_ORCID,
    }


def make_author(name, author_id):
    """One co-author.

    The publications page prints surnames, the home page prints "Walter J".
    Emitting `familyName` as well means both describe the same person rather
    than two differently-named ones.
    """
    name = name.strip(' ,')
    if not name:
        return None
    if name in AUTHOR_ALIASES:
        return {'@id': author_id}

    person = {'@type': 'Person', 'name': name}
    parts = name.split()
    # Only initials may be taken for a given name. Matching any capitalised
    # last word split the particle names instead — "van den Homberg" became
    # familyName "van den", givenName "Homberg".
    if len(parts) > 1 and re.fullmatch(r'[A-Z]+(?:-[A-Z]+)*', parts[-1]):
        person['familyName'] = ' '.join(parts[:-1])
        person['givenName'] = parts[-1]
    else:
        person['familyName'] = name
    return person


def normalise_name(name):
    """Surnames as the page and Crossref each write them, made comparable."""
    return (name.replace('\u2019', "'").replace('\xa0', ' ')
            .casefold().strip())


def enrich(article, meta):
    """Merge what Crossref knows about a journal paper into its node.

    The full listing prints surnames only, so without this every co-author
    is a Person with a family name and nothing to match on. Crossref has
    the given names, and the ISSN, volume, issue and pages that make the
    venue an identifier rather than a label. Matched by DOI; a surname the
    record does not list is left as the page wrote it.
    """
    doi = (article.get('identifier') or {}).get('value')
    info = (meta or {}).get(doi)
    if not info:
        return article

    pending = {}
    for family, given in info.get('authors', []):
        pending.setdefault(normalise_name(family), []).append((family, given))
    for author in article.get('author', []):
        if '@type' not in author or author.get('givenName'):
            continue
        matches = pending.get(normalise_name(author['familyName']))
        if matches:
            family, given = matches.pop(0)
            author['familyName'] = family
            author['givenName'] = given
            author['name'] = f'{given} {family}'

    periodical = article.get('isPartOf')
    if periodical:
        if info.get('journal') and info['journal'] != periodical['name']:
            periodical['alternateName'] = info['journal']
        if info.get('issn'):
            issn = info['issn']
            periodical['issn'] = issn[0] if len(issn) == 1 else issn
        container = periodical
        if info.get('volume'):
            container = {'@type': 'PublicationVolume',
                         'volumeNumber': info['volume'],
                         'isPartOf': container}
        if info.get('issue'):
            container = {'@type': 'PublicationIssue',
                         'issueNumber': info['issue'],
                         'isPartOf': container}
        article['isPartOf'] = container
    if info.get('pages'):
        article['pagination'] = info['pages']
    return article


def periodical_of(article):
    """The Periodical at the bottom of an article's isPartOf chain."""
    node = article.get('isPartOf')
    while node and node.get('@type') != 'Periodical':
        node = node.get('isPartOf')
    return node


def article_from(pub, fallback_year, author_id, dates=None):
    """Build one ScholarlyArticle, or None if the block has no title."""
    title = text_of(pub, 'pub-title')
    if not title:
        return None

    doi = doi_of(pub)
    cite = text_of(pub, 'pub-cite')
    year_match = YEAR_RE.search(cite)
    if year_match:
        year = year_match.group(1)
    else:
        year = text_of(pub, 'pub-year').strip() or fallback_year
        year = year if re.fullmatch(r'\d{4}', year or '') else fallback_year

    article = {'@type': 'ScholarlyArticle', 'name': title, 'headline': title}

    if doi:
        article['@id'] = f'https://doi.org/{doi}'
        article['url'] = f'https://doi.org/{doi}'
        article['sameAs'] = f'https://doi.org/{doi}'
        article['identifier'] = {
            '@type': 'PropertyValue',
            'propertyID': 'DOI',
            'value': doi,
        }

    authors = [make_author(part, author_id)
               for part in text_of(pub, 'pub-authors').split(',')]
    authors = [author for author in authors if author]
    if authors:
        article['author'] = authors

    if year:
        # The precise date where the registration agency has one, the year
        # otherwise. Both are valid schema.org dates.
        article['datePublished'] = (dates or {}).get(doi, year)

    # A German title inside an English page, marked in the markup with a
    # lang-de class, which is also what gives the page its lang attribute.
    title_node = pub.find('pub-title')
    if title_node:
        for cls in title_node.classes:
            if cls.startswith('lang-'):
                article['inLanguage'] = cls.split('-', 1)[1]

    journal = text_of(pub, 'pub-badge', 'tag')
    if journal:
        article['isPartOf'] = {'@type': 'Periodical', 'name': journal}

    summary = text_of(pub, 'pub-summary')
    if summary:
        # `description` only: this line is the site's own one-sentence gloss,
        # and a consumer reading `abstract` would take it for the abstract
        # the paper was published with.
        article['description'] = summary

    if cite:
        article['citation'] = cite

    return article


def absolutise(value, site_url, key=None):
    """Expand site-relative "@id"/"url" values against SITEURL.

    "#node" and "/path" become "<siteurl>/#node" and "<siteurl>/path". With an
    empty SITEURL — the development build — they stay relative, so a local
    preview contains no production domain anywhere.
    """
    if isinstance(value, dict):
        return {k: absolutise(v, site_url, k) for k, v in value.items()}
    if isinstance(value, list):
        return [absolutise(v, site_url, key) for v in value]
    if (key in ('@id', 'url', 'image')
            and isinstance(value, str) and value[:1] in ('#', '/')):
        return f'{site_url}{"/" if value[0] == "#" else ""}{value}'
    return value


def referenced_ids(value, found=None):
    """Every bare {"@id": ...} reference anywhere in a graph."""
    found = set() if found is None else found
    if isinstance(value, dict):
        if set(value) == {'@id'}:
            found.add(value['@id'])
        for item in value.values():
            referenced_ids(item, found)
    elif isinstance(value, list):
        for item in value:
            referenced_ids(item, found)
    return found


def resolve_references(nodes, available):
    """Append any referenced node that is defined elsewhere in the site graph.

    A page whose Person carries `affiliation: {"@id": "…#organization"}` should
    ship the Organization too, or the reference dangles for anything reading
    that page on its own.
    """
    present = {n.get('@id') for n in nodes if n.get('@id')}
    by_id = {n.get('@id'): n for n in available if n.get('@id')}
    for ref in sorted(referenced_ids(nodes) - present):
        if ref in by_id:
            nodes.append(by_id[ref])
            present.add(ref)
    return nodes


def build_graph(content, page_url, page_name, site_url,
                person_node=None, dates=None, meta=None):
    tree = Tree()
    tree.feed(content)
    author_id = f'{site_url}/{AUTHOR_FRAGMENT}' if site_url else AUTHOR_FRAGMENT
    person_node = person_node or author_node(author_id)

    articles = []
    for group in tree.root.find_all('pub-group'):
        year = group.id[1:] if re.fullmatch(r'y\d{4}', group.id) else ''
        for pub in group.find_all('pub'):
            article = article_from(pub, year, author_id, dates)
            if article:
                articles.append(enrich(article, meta))

    grouped = {id(pub) for group in tree.root.find_all('pub-group')
               for pub in group.find_all('pub')}
    for pub in tree.root.find_all('pub'):
        if id(pub) not in grouped:
            article = article_from(pub, '', author_id, dates)
            if article:
                articles.append(enrich(article, meta))

    if not articles:
        return None

    graph = [person_node]

    # Only the full listing is a CollectionPage; a page that merely features
    # papers is not the bibliography.
    if tree.root.find('pub-group'):
        graph.append({
            '@type': 'CollectionPage',
            '@id': f'{page_url}#webpage',
            'name': page_name,
            'url': page_url,
            'about': {'@id': author_id},
            'hasPart': [{'@id': a['@id']} for a in articles if '@id' in a],
        })

    return {'@context': 'https://schema.org', '@graph': graph + articles}


def to_script_body(graph):
    """JSON safe to drop inside a <script> element.

    Escaping the angle brackets means a "</script>" appearing in a title or
    abstract cannot close the element early.
    """
    body = json.dumps(graph, indent=2, ensure_ascii=False)
    return (body.replace('&', '\\u0026')
                .replace('<', '\\u003c')
                .replace('>', '\\u003e'))


def site_nodes(settings, siteurl, *ids):
    """The named nodes of R_SITE_GRAPH, absolutised, in the order given.

    An Insight's graph references the Person as its author and the
    Organization as its publisher, so both have to travel with it: a page
    that points at an @id it does not define cannot be read on its own.
    """
    site_graph = settings.get('R_SITE_GRAPH') or []
    by_id = {node.get('@id'): node for node in site_graph}
    return [absolutise(by_id[i], siteurl) for i in ids if i in by_id]


LICENSE_URLS = {
    'CC BY 4.0': 'https://creativecommons.org/licenses/by/4.0/',
    'CC BY-SA 4.0': 'https://creativecommons.org/licenses/by-sa/4.0/',
    'CC BY-NC 4.0': 'https://creativecommons.org/licenses/by-nc/4.0/',
    'CC0 1.0': 'https://creativecommons.org/publicdomain/zero/1.0/',
}


def cited_dois(content):
    """Every DOI the rendered piece links, in order, without duplicates."""
    found = re.findall(r'https://doi\.org/(10\.[^"\'<\s]+)', content)
    return list(dict.fromkeys(d.rstrip('.,;') for d in found))


def page_label(page):
    """The breadcrumb leaf: the page's own name, not its browser title.

    `:title:` carries the site name because it is the complete <title>, and
    Google renders the breadcrumb `name` verbatim — "Publications, RNA
    Forecast | Michael T. Wolfinger" is not a breadcrumb.
    """
    label = (getattr(page, 'hero_kicker', None)
             or getattr(page, 'hero_title', None) or page.title)
    return re.split(r'\s*[|,]\s*', label)[0].strip()


def breadcrumb(trail, siteurl):
    """A BreadcrumbList for a page nested below the root."""
    return {
        '@type': 'BreadcrumbList',
        '@id': f'{trail[-1][1]}#breadcrumb',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i, 'name': name, 'item': url}
            for i, (name, url) in enumerate(trail, start=1)],
    }


def article_node(article, settings, siteurl):
    """One schema.org Article, built from the article's own metadata."""
    url = f'{siteurl}/{article.url}' if siteurl else f'/{article.url}'
    author_id = absolutise(AUTHOR_FRAGMENT, siteurl, '@id')
    org_id = absolutise('#organization', siteurl, '@id')

    image = getattr(article, 'hero_image', None) or settings.get('M_SOCIAL_IMAGE')
    description = getattr(article, 'description', '') or ''
    if not description:
        description = re.sub(r'<[^>]+>', ' ', getattr(article, 'summary', '') or '')
        description = ' '.join(description.split())

    node = {
        # A DOI, a deposited abstract, a version, a licence and a reference
        # list: ScholarlyArticle is a subtype of Article, so nothing a
        # generic consumer reads is lost by being precise here.
        '@type': 'ScholarlyArticle',
        '@id': f'{url}#article',
        'headline': article.title,
        'name': article.title,
        'url': url,
        'mainEntityOfPage': {'@type': 'WebPage', '@id': url},
        'datePublished': article.date.date().isoformat(),
        'dateModified': (getattr(article, 'modified', None)
                         or article.date).date().isoformat(),
        'inLanguage': getattr(article, 'lang', None) or 'en',
        'author': {'@id': author_id},
        'publisher': {'@id': org_id},
        'isAccessibleForFree': True,
    }
    subtitle = getattr(article, 'subtitle', None)
    if subtitle:
        # The Scholar tags, the library listing and the deposit record all
        # carry "title: subtitle"; alternativeHeadline is where the graph
        # says the same thing.
        node['alternativeHeadline'] = subtitle
    if description:
        node['description'] = description
    # The bibliographic abstract, the same text the deposit record carries.
    # `abstract` is the scholarly property; `description` is what generic
    # consumers read — the publications page makes the same distinction.
    # `bib_abstract`, because docutils reserves `abstract` for a body topic.
    abstract = getattr(article, 'bib_abstract', None)
    if abstract:
        node['abstract'] = abstract
    if image:
        url_ = absolutise(f'/{image.lstrip("/")}', siteurl, 'image')
        # An ImageObject with its dimensions, not a bare URL: consumers that
        # check whether an image is large enough cannot do so without them.
        node['image'] = ({'@type': 'ImageObject', 'url': url_,
                          'width': 1200, 'height': 630}
                         if url_.endswith('og-card.png') else url_)
    keywords = [tag.name for tag in getattr(article, 'tags', None) or []]
    if keywords:
        node['keywords'] = keywords

    # From metadata.yaml, by way of the generated article: an Insight that has
    # been deposited says so here too, so the page and the archival record
    # describe one publication rather than two.
    version = getattr(article, 'version', None)
    if version:
        node['version'] = version
    series = getattr(article, 'series', None)
    number = getattr(article, 'number', None)
    if series:
        # The series is the periodical and the Insight is an issue of it.
        # Naming the *issue* after the series, as this once did, says the
        # publication is called "RNA Forecast Insights 1".
        periodical = {'@type': 'Periodical', 'name': series,
                      'publisher': {'@id': org_id}}
        node['isPartOf'] = ({'@type': 'PublicationIssue',
                             'issueNumber': number,
                             'isPartOf': periodical}
                            if number else periodical)
    doi = getattr(article, 'doi', None)
    if doi:
        node['identifier'] = {'@type': 'PropertyValue',
                              'propertyID': 'DOI', 'value': doi}
        node['sameAs'] = f'https://doi.org/{doi}'
    # The archival PDF, published beside the article for Google Scholar.
    # citation_pdf_url in the head already points at it; this is the same
    # file for a consumer reading the graph.
    if article.slug in (settings.get('INSIGHT_PDFS') or {}):
        node['encoding'] = {
            '@type': 'MediaObject',
            'encodingFormat': 'application/pdf',
            'contentUrl': f'{url}{article.slug}.pdf',
        }
    license_ = getattr(article, 'license', None)
    if license_:
        # schema.org's range for license is a URL or a CreativeWork; the
        # human string belongs on the page, not in the graph.
        node['license'] = LICENSE_URLS.get(license_, license_)

    # Everything the piece cites, by DOI. The bibliography is already on the
    # page; this is what makes it legible to a citation graph.
    cited = cited_dois(getattr(article, 'content', '') or '')
    own = (getattr(article, 'doi', None) or '').lower()
    cited = [d for d in cited if d.lower() != own]
    if cited:
        node['citation'] = [
            {'@type': 'ScholarlyArticle',
             '@id': f'https://doi.org/{doi}',
             'identifier': {'@type': 'PropertyValue',
                            'propertyID': 'DOI', 'value': doi}}
            for doi in cited]
    return node


def attach_articles(article_generator):
    """Article JSON-LD for every published Insight."""
    settings = article_generator.settings
    siteurl = settings.get('SITEURL', '')

    for article in article_generator.articles:
        nodes = site_nodes(settings, siteurl, AUTHOR_FRAGMENT, '#organization')
        nodes.append(article_node(article, settings, siteurl))
        root = f'{siteurl}/' if siteurl else '/'
        nodes.append(breadcrumb(
            [('Home', root),
             ('Insights', f'{root}insights/'),
             (article.title, f'{root}insights/{article.slug}/')], siteurl))
        article.jsonld = to_script_body(
            {'@context': 'https://schema.org', '@graph': nodes})
        logger.info('scholarly: Article node on %s', article.slug)


def insights_nodes(page, articles, settings, siteurl):
    """The library page: a CollectionPage whose list points at each Insight.

    The list items reference the article nodes by @id, the same @id each
    Insight's own page uses, and a summary node for each travels with the
    page so that nothing dangles: headline, URL, date, author, publisher.
    """
    page_url = f'{siteurl}/{page.url}' if siteurl else f'/{page.url}'
    ordered = sorted(articles, key=lambda a: a.date, reverse=True)
    summaries = []
    for article in ordered:
        url = f'{siteurl}/{article.url}' if siteurl else f'/{article.url}'
        summaries.append({
            '@type': 'ScholarlyArticle',
            '@id': f'{url}#article',
            'headline': article.title,
            'url': url,
            'datePublished': article.date.date().isoformat(),
            'author': {'@id': absolutise(AUTHOR_FRAGMENT, siteurl, '@id')},
            'publisher': {'@id': absolutise('#organization', siteurl, '@id')},
        })
    items = [
        {'@type': 'ListItem', 'position': i, 'item': {'@id': node['@id']}}
        for i, node in enumerate(summaries, start=1)
    ]
    collection = {
        '@type': 'CollectionPage',
        '@id': f'{page_url}#webpage',
        'url': page_url,
        'name': page_label(page),
        'about': {'@id': absolutise('#organization', siteurl, '@id')},
    }
    if items:
        collection['mainEntity'] = {
            '@type': 'ItemList', 'numberOfItems': len(items),
            'itemListOrder': 'https://schema.org/ItemListOrderDescending',
            'itemListElement': items,
        }
    return [collection] + summaries


def full_person(settings, siteurl, fallback_id):
    """The site's Person node, or a minimal stand-in.

    /publications/ used to build its own thin Person — same @id, five
    properties instead of thirteen and `sameAs` a string instead of a list —
    so a consumer merging the pages saw one identifier describing two
    different people.
    """
    for node in settings.get('R_SITE_GRAPH') or []:
        if node.get('@id') == AUTHOR_FRAGMENT:
            return absolutise(node, siteurl)
    return author_node(fallback_id)


PAGE_TYPES = {'WebPage', 'CollectionPage', 'ProfilePage', 'AboutPage',
              'ContactPage'}


def git_dates(source):
    """(first commit, last commit) of a source file as ISO 8601 date-times, or None.

    Google's ProfilePage guidance asks for dateCreated and dateModified;
    the repository knows both, the way the sitemap knows lastmod. Needs the
    full history (CI checks out with fetch-depth: 0).

    Both are typed DateTime by schema.org, so the time and UTC offset that
    `git log --format=%cI` already returns are kept. Truncating these to a bare
    date made Search Console report "Invalid date/time value" for both
    properties on /about/ from 7 November 2026.
    """
    import subprocess
    if not source or not os.path.exists(source):
        return None
    try:
        out = subprocess.run(
            ['git', 'log', '--format=%cI', '--', os.path.basename(source)],
            cwd=os.path.dirname(source) or '.', capture_output=True,
            text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    dates = out.stdout.split()
    if out.returncode != 0 or not dates:
        return None
    return dates[-1], dates[0]


def date_profile(nodes, source):
    for node in nodes:
        if node.get('@type') == 'ProfilePage':
            found = git_dates(source)
            if found:
                node.setdefault('dateCreated', found[0])
                node.setdefault('dateModified', found[1])
    return nodes


def situate(nodes, siteurl):
    """Attach every page node to the site it is a page of.

    Only /research/ carried `isPartOf` and `inLanguage`, so every other page
    node floated free of the WebSite node.
    """
    for node in nodes:
        if node.get('@type') in PAGE_TYPES:
            node.setdefault('isPartOf',
                            {'@id': absolutise('#website', siteurl, '@id')})
            node.setdefault('inLanguage', 'en')
    return nodes


def attach(page_generator):
    settings = page_generator.settings
    siteurl = settings.get('SITEURL', '')
    site_graph = settings.get('R_SITE_GRAPH') or []
    page_graphs = settings.get('R_PAGE_GRAPHS') or {}
    author_id = absolutise(AUTHOR_FRAGMENT, siteurl, '@id')
    person = next((n for n in site_graph
                   if n.get('@id') == AUTHOR_FRAGMENT), None)

    for page in page_generator.pages:
        is_home = getattr(page, 'save_as', '') == 'index.html'
        has_pubs = page.content and 'pub-title' in page.content
        is_insights = page.slug == 'insights'
        extra = page_graphs.get(page.slug)
        if not is_home and not has_pubs and not extra and not is_insights:
            continue

        page_url = f'{siteurl}/{page.url}' if siteurl else f'/{page.url}'
        graph = build_graph(page.content or '', page_url, page_label(page),
                            siteurl,
                            full_person(settings, siteurl, author_id),
                            settings.get('R_PUB_DATES'),
                            settings.get('R_PUB_META'))
        nodes = graph['@graph'] if graph else []

        if is_home:
            nodes = [n for n in nodes if n.get('@id') != author_id]
            nodes = absolutise(site_graph, siteurl) + nodes
        elif is_insights:
            articles = page_generator.context.get('articles') or []
            nodes = site_nodes(settings, siteurl,
                               AUTHOR_FRAGMENT, '#organization')
            nodes += insights_nodes(page, articles, settings, siteurl)
        elif extra:
            nodes = [n for n in nodes if n.get('@id') != author_id]
            lead = [person] if person else []
            nodes = absolutise(lead + extra, siteurl) + nodes
            nodes = resolve_references(nodes, absolutise(site_graph, siteurl))
            nodes = date_profile(nodes, getattr(page, 'source_path', None))

        if not nodes:
            continue

        # Whatever a page's nodes point at travels with them. The fuller
        # Person carries an affiliation, so /publications/ now references the
        # Organization and has to ship it too.
        nodes = resolve_references(situate(nodes, siteurl),
                                   absolutise(site_graph, siteurl))

        if page.url and page.url not in ('', 'index.html'):
            nodes.append(breadcrumb(
                [('Home', f'{siteurl}/' if siteurl else '/'),
                 (page_label(page), page_url)], siteurl))

        page.jsonld = to_script_body(
            {'@context': 'https://schema.org', '@graph': nodes})
        count = sum(1 for n in nodes if n.get('@type') == 'ScholarlyArticle')
        logger.info('scholarly: %s node(s), %s publication(s) on %s',
                    len(nodes), count, page.slug)


def register():
    signals.page_generator_finalized.connect(attach)
    signals.article_generator_finalized.connect(attach_articles)
