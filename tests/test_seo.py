"""Everything a search engine or an AI crawler reads: metadata, robots,
sitemap, llms.txt and the structured-data graph on the real build."""

import re
import subprocess
import sys
from datetime import datetime

import pytest

from scripts import check_build

from conftest import graphs_in, nodes_of, read

PAGES = ['index.html', 'research/index.html', 'publications/index.html',
         'insights/index.html', 'about/index.html', 'training/index.html', 'structure-review/index.html',
         'impressum/index.html', 'datenschutz/index.html',
         'list/index.html', 'list/check-inbox/index.html',
         'list/confirmed/index.html', 'list/unsubscribed/index.html']

AUTHOR_ID = 'https://rnaforecast.com/#michael-t-wolfinger'
ORG_ID = 'https://rnaforecast.com/#organization'


@pytest.mark.parametrize('rel', PAGES)
def test_every_page_has_the_basics(site, rel):
    html = read(site / rel)
    assert '<link rel="canonical"' in html
    assert '<meta name="description"' in html
    assert '<meta property="og:title"' in html
    lang = 'de' if rel.startswith(('impressum', 'datenschutz')) else 'en'
    assert re.search(rf'<html lang="{lang}"', html), rel


@pytest.mark.parametrize('rel', ['impressum/index.html', 'datenschutz/index.html'])
def test_the_legal_pages_are_german(site, rel):
    """Austrian law, Austrian language: § 25 MedienG and the DSGVO notice
    are written in German, like michaelwolfinger.com's, and say so."""
    html = read(site / rel)
    assert '<html lang="de"' in html
    assert 'Österreich' in html
    word = 'Offenlegung' if rel.startswith('impressum') else 'Datenschutzbehörde'
    assert word in html


@pytest.mark.parametrize('rel', PAGES)
def test_the_share_card_is_offered_wherever_it_is_promised(site, rel):
    html = read(site / rel)
    assert 'twitter:card' in html
    assert 'og:image' in html
    assert 'static/images/og-card.png' in html


def test_the_share_card_exists_at_the_expected_size(site):
    from scripts.check_build import OG_CARD, OG_CARD_SIZE, png_size
    assert png_size(site / OG_CARD) == OG_CARD_SIZE


def test_titles_and_descriptions_are_unique_and_sized(site):
    """Two pages with one title or one description compete with each other
    in a result list; a description under 50 chars gets padded by the crawler."""
    titles, descs = {}, {}
    for page in sorted(site.rglob('*.html')):
        html = read(page)
        title = re.search(r'<title>(.*?)</title>', html, re.S).group(1).strip()
        desc = re.search(r'<meta name="description" content="([^"]*)"', html).group(1)
        assert title not in titles, f'{page} shares its title with {titles[title]}'
        assert desc not in descs, f'{page} shares its description with {descs[desc]}'
        assert len(title) <= 65, f'{page}: title is {len(title)} chars'
        assert check_build.MIN_DESCRIPTION <= len(desc) <= check_build.MAX_DESCRIPTION, (
            f'{page}: description is {len(desc)} chars')
        titles[title], descs[desc] = page, page


def test_every_icon_the_head_promises_exists(site):
    """Modern tabs take the SVG, iOS the touch icon, installers the manifest."""
    html = read(site / 'index.html')
    for rel, href in (('icon', '/favicon.svg'), ('apple-touch-icon', '/apple-touch-icon.png'),
                      ('manifest', '/site.webmanifest')):
        assert f'rel="{rel}" href="https://rnaforecast.com{href}"' in html, rel
        assert (site / href.lstrip('/')).is_file(), href
    import json
    manifest = json.loads(read(site / 'site.webmanifest'))
    for icon in manifest['icons']:
        assert (site / icon['src'].lstrip('/')).is_file(), icon['src']
        w, h = check_build.png_size(site / icon['src'].lstrip('/'))
        assert icon['sizes'] == f'{w}x{h}', icon


def test_content_images_load_lazily_and_hero_images_do_not(site):
    """Every image RST places is below the template-drawn hero.

    The two are told apart by their URL: a template writes an absolute one
    through format_siteurl, RST leaves the path relative."""
    for page in sorted(site.rglob('*.html')):
        html = read(page)
        body = html.split('<main', 1)[1].split('</main>', 1)[0]
        for tag in re.findall(r'<img[^>]*>', body, re.S):
            from_template = 'src="https://rnaforecast.com/' in tag
            if from_template:
                assert 'loading="lazy"' not in tag, f'{page}: hero image lazy: {tag[:80]}'
            else:
                assert 'loading="lazy"' in tag, f'{page}: content image eager: {tag[:80]}'


NOINDEX = ['thanks/index.html', 'waitlist/index.html', '404.html',
           'impressum/index.html', 'datenschutz/index.html',
           'list/check-inbox/index.html', 'list/confirmed/index.html',
           'list/unsubscribed/index.html']


def test_pages_that_should_not_be_indexed_say_so(site):
    for rel in NOINDEX:
        assert '<meta name="robots" content="noindex, follow" />' in read(site / rel), rel


def test_indexable_pages_are_not_accidentally_noindexed(site):
    for rel in PAGES:
        if rel in NOINDEX:
            continue
        assert 'noindex' not in read(site / rel), rel


# --- robots.txt -----------------------------------------------------------

def robots(site):
    return read(site / 'robots.txt')


def test_robots_points_at_the_sitemap(site):
    assert re.search(r'(?im)^Sitemap:\s*https://rnaforecast\.com/sitemap\.xml',
                     robots(site))


@pytest.mark.parametrize('agent', [
    'GPTBot', 'ClaudeBot', 'PerplexityBot', 'CCBot', 'Google-Extended',
    'OAI-SearchBot', 'Applebot-Extended', 'meta-externalagent',
])
def test_ai_crawlers_are_welcome(site, agent):
    assert re.search(rf'(?im)^User-agent:\s*{re.escape(agent)}\s*$', robots(site))


def test_no_crawler_is_blanket_disallowed(site):
    assert not re.search(r'(?im)^Disallow:\s*/\s*$', robots(site))


def robots_records(site):
    """A named agent group does not inherit the rules of the '*' group."""
    records = [r for r in re.split(r'\n\s*\n', robots(site))
               if re.search(r'(?im)^User-agent:', r)]
    assert len(records) >= 3
    return [(re.findall(r'(?im)^User-agent:\s*(\S+)', r), r) for r in records]


@pytest.mark.parametrize('path', check_build.EXCLUDED_PATHS)
def test_search_engines_may_fetch_the_legal_pages(site, path):
    """The pages leave the index by noindex, and a crawler that is kept off
    a page never sees its tag: that is how both legal pages ended up listed
    as 'Indexed, though blocked by robots.txt' in October 2026."""
    seen = 0
    for agents, record in robots_records(site):
        if any(a in check_build.SEARCH_AGENTS for a in agents):
            seen += 1
            assert not re.search(rf'(?im)^Disallow:\s*{re.escape(path)}\s*$',
                                 record), agents
    assert seen, 'no robots.txt record names a search engine'


@pytest.mark.parametrize('path', check_build.EXCLUDED_PATHS)
def test_everyone_else_is_kept_off_the_legal_pages(site, path):
    """AI agents and the unnamed rest do not honour noindex; for them the
    page is simply off limits."""
    for agents, record in robots_records(site):
        if not any(a in check_build.SEARCH_AGENTS for a in agents):
            assert re.search(rf'(?im)^Disallow:\s*{re.escape(path)}\s*$',
                             record), agents


def test_googlebot_has_its_own_record(site):
    """The '*' group disallows the legal pages, so Googlebot has to be
    named explicitly or it inherits that and never sees the noindex."""
    assert any('Googlebot' in agents for agents, _ in robots_records(site))


@pytest.mark.parametrize('path', check_build.EXCLUDED_PATHS)
def test_llms_txt_does_not_point_at_the_legal_pages(site, path):
    llms = read(site / 'llms.txt')
    links = re.findall(r'\[([^\]]+)\]\((https?://[^)]+)\)', llms)
    assert not [u for _, u in links if path in u]


def test_llms_txt_says_the_legal_pages_are_out_of_scope(site):
    llms = read(site / 'llms.txt')
    assert '/impressum/ and /datenschutz/ are out of scope' in llms


@pytest.mark.parametrize('path', check_build.EXCLUDED_PATHS)
def test_the_legal_pages_are_absent_from_the_sitemap(site, path):
    assert path not in read(site / 'sitemap.xml')


# --- sitemap --------------------------------------------------------------

def test_sitemap_lists_the_public_pages(site):
    """The fixed pages, plus however many Insights are published."""
    sitemap = read(site / 'sitemap.xml')
    locs = set(re.findall(r'<loc>([^<]+)</loc>', sitemap))
    expected = {
        'https://rnaforecast.com/',
        'https://rnaforecast.com/about/',
        'https://rnaforecast.com/insights/',
        'https://rnaforecast.com/publications/',
        'https://rnaforecast.com/research/',
        'https://rnaforecast.com/services/',
        'https://rnaforecast.com/training/',
        'https://rnaforecast.com/training/local-ai-tools/',
        'https://rnaforecast.com/list/',
        'https://rnaforecast.com/structure-review/',
        'https://rnaforecast.com/target-site-accessibility/',
    }
    assert expected <= locs
    insights = {loc for loc in locs - expected
                if loc.startswith('https://rnaforecast.com/insights/')}
    assert locs == expected | insights, locs - expected - insights


def test_sitemap_carries_no_noise_fields(site):
    sitemap = read(site / 'sitemap.xml')
    assert '<changefreq>' not in sitemap
    assert '<priority>' not in sitemap


def test_lastmod_is_a_valid_w3c_datetime(site):
    stamps = re.findall(r'<lastmod>([^<]+)</lastmod>', read(site / 'sitemap.xml'))
    assert len(stamps) > 1
    for stamp in stamps:
        assert re.fullmatch(
            r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}[+-]\d{2}:\d{2}', stamp), stamp


def test_lastmod_comes_from_the_commit_date(site, repo):
    """Not from the build clock.

    Deliberately not asserting that the values differ: pages changed in the
    same commit share a date, and a fresh CI checkout gives every file the
    same mtime, so distinctness is not a property of a correct sitemap.
    """
    committed = subprocess.run(
        ['git', 'log', '-1', '--format=%cI', '--', 'content/pages/index.rst'],
        cwd=repo, capture_output=True, text=True)
    if committed.returncode != 0 or not committed.stdout.strip():
        pytest.skip('no git history available')

    expected = datetime.fromisoformat(committed.stdout.strip())
    home = re.search(
        r'<loc>[^<]*rnaforecast\.com/</loc>\s*<lastmod>([^<]+)</lastmod>',
        read(site / 'sitemap.xml'))
    assert home, 'home page missing from the sitemap'
    assert datetime.fromisoformat(home.group(1)) == expected


def test_rebuilding_does_not_move_lastmod(site, tmp_path, repo):
    """The whole point: an unchanged rebuild must not look like a change."""
    again = tmp_path / 'again'
    result = subprocess.run(
        [sys.executable, '-m', 'pelican', 'content', '-o', str(again),
         '-s', 'publishconf.py'],
        cwd=repo, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr

    first = re.findall(r'<lastmod>([^<]+)</lastmod>', read(site / 'sitemap.xml'))
    second = re.findall(r'<lastmod>([^<]+)</lastmod>', read(again / 'sitemap.xml'))
    assert first == second and first


# --- llms.txt -------------------------------------------------------------

def test_llms_txt_describes_the_real_pages(site):
    llms = read(site / 'llms.txt')
    assert llms.startswith('# RNA Forecast')
    for path in ['/research/', '/publications/', '/about/']:
        assert f'https://rnaforecast.com{path}' in llms


def test_llms_txt_links_resolve(site):
    llms = read(site / 'llms.txt')
    for url in re.findall(r'https://rnaforecast\.com(/[^)\s]*)', llms):
        target = site / url.strip('/')
        if target.suffix:
            assert target.is_file(), url
        else:
            assert (target / 'index.html').is_file() or target.is_file(), url


# --- structured data on the built site ------------------------------------

def test_the_about_page_is_a_profile_page_for_the_person(site):
    """The type Google reads to work out whose profile a page is."""
    page = site / 'about' / 'index.html'
    profile, = nodes_of(page, 'ProfilePage')
    assert profile['mainEntity'] == {'@id': AUTHOR_ID}
    assert profile['url'] == 'https://rnaforecast.com/about/'


def test_only_the_about_page_claims_to_be_a_profile(site):
    """The home page is about the platform, not the person."""
    for rel in ['index.html', 'research/index.html', 'publications/index.html']:
        assert nodes_of(site / rel, 'ProfilePage') == [], rel


def test_the_person_carries_identity_and_affiliation(site):
    person, = nodes_of(site / 'about' / 'index.html', 'Person')
    assert person['@id'] == AUTHOR_ID
    assert person['identifier'] == {
        '@type': 'PropertyValue', 'propertyID': 'ORCID',
        'value': 'https://orcid.org/0000-0003-0925-5205'}
    assert person['worksFor'] == {'@id': ORG_ID}
    assert person['image'].startswith('https://rnaforecast.com/')
    affiliations = person['affiliation']
    assert affiliations[0] == {'@id': 'https://rnaforecast.com/#organization'}
    assert any('Theoretical Biochemistry Group' in a.get('name', '') for a in affiliations[1:])
    assert person['knowsAbout']
    for profile in ['orcid.org', 'scholar.google', 'github.com', 'scopus.com']:
        assert any(profile in s for s in person['sameAs']), profile


def test_no_page_graph_leaves_a_dangling_reference(site):
    """A page must ship every node it points at, or it cannot be read alone."""
    for page in sorted(site.rglob('*.html')):
        for graph in graphs_in(page):
            nodes = graph.get('@graph', [])
            present = {n.get('@id') for n in nodes if n.get('@id')}

            def refs(value, out):
                if isinstance(value, dict):
                    if set(value) == {'@id'}:
                        out.add(value['@id'])
                    for item in value.values():
                        refs(item, out)
                elif isinstance(value, list):
                    for item in value:
                        refs(item, out)
                return out

            assert not (refs(nodes, set()) - present), page.name


def test_the_home_page_declares_the_person_and_organization(site):
    types = {node.get('@type')
             for graph in graphs_in(site / 'index.html')
             for node in graph.get('@graph', [])}
    assert {'Person', 'Organization', 'WebPage'} <= types


def test_every_publication_reaches_the_graph(site):
    page = site / 'publications' / 'index.html'
    articles = nodes_of(page, 'ScholarlyArticle')
    assert len(articles) == len(re.findall(r'class="[^"]*\bpub-title\b[^"]*"',
                                           read(page)))
    assert all('@id' in a for a in articles), 'every paper should carry its DOI'


def test_every_publication_is_fully_described(site):
    """The fields academic and LLM consumers need to tie a paper together."""
    articles = nodes_of(site / 'publications' / 'index.html', 'ScholarlyArticle')
    # The page's own count line is the single source for how many there
    # are, so adding a paper cannot leave this test asserting a stale
    # number that happens to still pass.
    stated = int(re.search(r'(\d+) published papers',
                           read(site / 'publications' / 'index.html')).group(1))
    assert len(articles) == stated
    for article in articles:
        assert article['name'] and article['headline']
        assert article['url'].startswith('https://doi.org/')
        assert article['identifier']['propertyID'] == 'DOI'
        assert article['datePublished']
        from plugins.scholarly import periodical_of
        assert periodical_of(article)['name']
        assert article['description']
        # The site's one-line gloss is not the paper's published abstract.
        assert 'abstract' not in article
        assert len(article['author']) > 1
        assert any(a.get('@id') == AUTHOR_ID for a in article['author'])


def test_every_doi_on_the_page_is_described(site):
    page = site / 'publications' / 'index.html'
    linked = set(re.findall(r'https://doi\.org/(10\.[^"\'<\s]+)', read(page)))
    described = {a['identifier']['value'] for a in nodes_of(page, 'ScholarlyArticle')}
    assert linked <= described


def test_the_author_node_is_the_same_entity_across_pages(site):
    """The hand-written home graph and the generated one must not fork."""
    home = {n['@id'] for n in nodes_of(site / 'index.html', 'Person')}
    pubs = {n['@id'] for n in nodes_of(site / 'publications' / 'index.html', 'Person')}
    assert home == pubs == {AUTHOR_ID}


def test_articles_are_attributed_to_that_node(site):
    articles = nodes_of(site / 'publications' / 'index.html', 'ScholarlyArticle')
    attributed = [a for a in articles
                  if any(author.get('@id') == AUTHOR_ID
                         for author in a.get('author', []))]
    assert len(attributed) == len(articles)


# --- structured data added after the 2026-09 audit -------------------------

def test_the_person_is_one_entity_across_every_page(site):
    """Same @id, same description — a thin copy on one page made the
    publications graph describe a different man from the rest of the site."""
    seen = {}
    for rel in PAGES:
        for node in nodes_of(site / rel, 'Person'):
            if node['@id'] == AUTHOR_ID:
                seen[rel] = node
    assert len(seen) > 1
    first = next(iter(seen.values()))
    for rel, node in seen.items():
        assert node == first, f'{rel} describes the Person differently'


def test_the_publisher_has_a_logo_and_a_legal_name(site):
    org, = [n for n in nodes_of(site / 'index.html', 'Organization')]
    assert org['legalName'] == 'RNA Forecast e.U.'
    assert org['logo']['@type'] == 'ImageObject'
    assert org['logo']['width'] >= 112, 'Google wants a logo of usable size'
    assert (site / org['logo']['url'].split('rnaforecast.com/')[1]).is_file()
    assert not org['email'].startswith('mailto:')


def test_the_site_itself_is_described(site):
    website, = nodes_of(site / 'index.html', 'WebSite')
    assert website['publisher'] == {'@id': 'https://rnaforecast.com/#organization'}
    assert website['inLanguage'] == 'en'


def test_every_page_below_the_root_has_a_breadcrumb(site):
    """Every page that carries a graph at all. The two legal pages carry
    none on purpose: they are noindex and out of the sitemap, so there is
    nothing to describe to a crawler that should not be listing them."""
    for rel in PAGES:
        if rel == 'index.html' or not graphs_in(site / rel):
            continue
        crumbs, = nodes_of(site / rel, 'BreadcrumbList')
        items = crumbs['itemListElement']
        assert items[0]['name'] == 'Home'
        assert [i['position'] for i in items] == list(range(1, len(items) + 1))


def test_the_insight_cites_what_it_cites(site):
    page = site / 'insights' / 'rna-structure-before-the-experiment' / 'index.html'
    if not page.is_file():
        pytest.skip('no published Insight')
    article, = nodes_of(page, 'ScholarlyArticle')
    cited = {c['identifier']['value'] for c in article['citation']}
    on_page = set(re.findall(r'https://doi\.org/(10\.[^"\'<\s]+)', read(page)))
    own = article['identifier']['value']
    assert cited == {d.rstrip('.,;') for d in on_page} - {own}
    assert len(cited) > 20


def test_the_licence_is_a_url(site):
    page = site / 'insights' / 'rna-structure-before-the-experiment' / 'index.html'
    if not page.is_file():
        pytest.skip('no published Insight')
    article, = nodes_of(page, 'ScholarlyArticle')
    assert article['license'].startswith('https://creativecommons.org/')


def test_a_work_not_in_english_says_so(site):
    german = [a for a in nodes_of(site / 'publications' / 'index.html',
                                  'ScholarlyArticle')
              if a.get('inLanguage')]
    assert german, 'the German review should carry inLanguage'
    assert all(a['inLanguage'] == 'de' for a in german)
    html = read(site / 'publications' / 'index.html')
    assert 'lang="de"' in html, 'and the markup should say so too'


def test_publication_dates_do_not_drift_from_the_page(site, repo):
    """R_PUB_DATES is a second source for dates, so it is pinned to the
    bibliography: every key must be a DOI on the page, and the years agree."""
    import importlib.util
    spec = importlib.util.spec_from_file_location('conf', repo / 'pelicanconf.py')
    conf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(conf)

    page = read(site / 'publications' / 'index.html')
    articles = {a['identifier']['value']: a
                for a in nodes_of(site / 'publications' / 'index.html',
                                  'ScholarlyArticle')}
    for doi, date in conf.R_PUB_DATES.items():
        assert doi in articles, f'{doi} is in R_PUB_DATES but not on the page'
        assert articles[doi]['datePublished'] == date
        assert re.search(rf'\({date[:4]}\)', page), f'{doi}: year disagrees'


def test_publication_metadata_does_not_drift_from_the_page(site, repo):
    """R_PUB_META is Crossref's view of each paper; it is pinned to the page:
    every key is a DOI on the page, the surnames agree in order, and the
    venue gains an ISSN. The owner is never in the map."""
    import importlib.util
    from plugins.scholarly import normalise_name, periodical_of
    spec = importlib.util.spec_from_file_location('conf', repo / 'pelicanconf.py')
    conf = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(conf)

    page = site / 'publications' / 'index.html'
    articles = {a['identifier']['value']: a
                for a in nodes_of(page, 'ScholarlyArticle')}
    for doi, info in conf.R_PUB_META.items():
        assert doi in articles, f'{doi} is in R_PUB_META but not on the page'
        article = articles[doi]
        listed = [normalise_name(a['familyName']) for a in article['author']
                  if '@type' in a]
        mapped = [normalise_name(f) for f, _ in info['authors']]
        assert listed == mapped, f'{doi}: page {listed} vs map {mapped}'
        assert all('Wolfinger' not in f for f, _ in info['authors'])
        for author in article['author']:
            if '@type' in author:
                assert author['givenName'], f'{doi}: {author}'
                assert author['name'] == f"{author['givenName']} {author['familyName']}"
        assert periodical_of(article)['issn']
        if info.get('volume'):
            chain = article['isPartOf']
            kinds = []
            while chain:
                kinds.append(chain['@type'])
                chain = chain.get('isPartOf')
            assert kinds[-1] == 'Periodical' and 'PublicationVolume' in kinds


def test_the_insights_list_points_at_the_article_nodes(site):
    """Each list item references an Insight by the @id its own page uses,
    and the summary node it points at travels with the list."""
    page = site / 'insights' / 'index.html'
    collection, = nodes_of(page, 'CollectionPage')
    items = collection['mainEntity']['itemListElement']
    present = {n['@id'] for n in nodes_of(page, 'ScholarlyArticle')}
    for item in items:
        assert item['item']['@id'] in present
        assert item['item']['@id'].endswith('/#article')
    insight = site / 'insights' / 'rna-structure-before-the-experiment' / 'index.html'
    if insight.is_file():
        own, = nodes_of(insight, 'ScholarlyArticle')
        assert own['@id'] in present


def test_the_profile_page_is_dated(site):
    # schema.org types both as DateTime, and Search Console rejects a bare date
    # as an invalid date/time value, so the time and offset must survive.
    profile, = nodes_of(site / 'about' / 'index.html', 'ProfilePage')
    pattern = r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:Z|[+-]\d{2}:\d{2})'
    assert re.fullmatch(pattern, profile['dateCreated'])
    assert re.fullmatch(pattern, profile['dateModified'])
    created = datetime.fromisoformat(profile['dateCreated'])
    modified = datetime.fromisoformat(profile['dateModified'])
    assert created <= modified


def test_the_person_and_organization_carry_registry_signals(site):
    person = next(n for n in nodes_of(site / 'index.html', 'Person')
                  if n['@id'] == AUTHOR_ID)
    assert person['honorificPrefix'] == 'Mag. Dr.'
    assert person['alumniOf']['name'] == 'University of Vienna'
    assert set(person['knowsLanguage']) == {'en', 'de'}
    assert person['address']['addressLocality'] == 'Purkersdorf'
    assert 'streetAddress' not in person['address']
    assert person['hasOccupation']['name']
    org, = nodes_of(site / 'index.html', 'Organization')
    assert org['vatID'] == 'ATU78022612'
    assert org['identifier']['value'] == 'FN 597678p'
    assert 'streetAddress' not in org['address']
    for course in nodes_of(site / 'training' / 'index.html', 'Course'):
        assert course['educationalLevel'] and course['audience']['educationalRole']


# --- how the site situates its own pages -----------------------------------

def test_a_breadcrumb_leaf_is_a_name_not_a_browser_title(site):
    """Google renders the breadcrumb `name` verbatim, and `:title:` carries
    the site name because it is the whole <title>."""
    expected = {'research': 'Research', 'publications': 'Publications',
                'insights': 'Insights', 'about': 'About'}
    for slug, name in expected.items():
        crumb, = nodes_of(site / slug / 'index.html', 'BreadcrumbList')
        leaf = crumb['itemListElement'][-1]
        assert leaf['name'] == name, (slug, leaf['name'])
        assert leaf['item'] == f'https://rnaforecast.com/{slug}/'


def test_every_page_node_belongs_to_the_website(site):
    for page in ['index.html', 'research/index.html', 'publications/index.html',
                 'insights/index.html', 'about/index.html']:
        nodes = [n for graph in graphs_in(site / page)
                 for n in graph['@graph']]
        pages = [n for n in nodes
                 if n.get('@type') in ('WebPage', 'CollectionPage',
                                       'ProfilePage')]
        assert pages, page
        for node in pages:
            assert node['isPartOf'] == {'@id': 'https://rnaforecast.com/#website'}
            assert node['inLanguage'] == 'en'
        assert any(n.get('@id') == 'https://rnaforecast.com/#website'
                   for n in nodes), f'{page} references a node it does not ship'


def test_the_organization_offers_a_way_to_reach_it(site):
    org, = nodes_of(site / 'index.html', 'Organization')
    assert org['contactPoint']['email']
    assert org['contactPoint']['url'].startswith('https://rnaforecast.com/')
    assert org['sameAs'] and org['logo']['width'] == 1000


# --- Content-Security-Policy -------------------------------------------------------------
# The consent gate is the only inline script the site runs, and the CSP served from the
# edge (Cloudflare, Rules → Transform Rules, "csp report-only") allows it by the SHA-256 of
# its exact bytes. If the script changes, the hash changes, and with an enforcing policy
# the consent banner would stop working on the live site. This pins the hash so the change
# is noticed here first.
CONSENT_SCRIPT_SHA256 = 'sha256-9ot0eA2Bg3RbhRnlDodbjPHc33BV2L2VhPuaXB4N2cw='
INLINE_SCRIPT = re.compile(r'<script(?P<attrs>[^>]*)>(?P<body>.*?)</script>', re.S)


def inline_script_hashes(html):
    import base64
    import hashlib
    hashes = set()
    for m in INLINE_SCRIPT.finditer(html):
        if 'src=' in m.group('attrs') or 'ld+json' in m.group('attrs'):
            continue
        digest = hashlib.sha256(m.group('body').encode('utf-8')).digest()
        hashes.add('sha256-' + base64.b64encode(digest).decode())
    return hashes


@pytest.mark.parametrize('page', PAGES)
def test_the_only_inline_script_is_the_consent_gate_with_the_pinned_hash(site, page):
    hashes = inline_script_hashes(read(site / page))
    assert hashes == {CONSENT_SCRIPT_SHA256}, (
        f'{page}: inline script hash is {sorted(hashes)}, pinned {CONSENT_SCRIPT_SHA256}. '
        'The consent script changed: update the Content-Security-Policy rule in Cloudflare '
        'for rnaforecast.com with the new hash, then the constant here.')
