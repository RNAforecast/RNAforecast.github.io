"""The training pages: stable anchors, a registration form for each scheduled
course, and terms on each page that match its structured data. /training/ is the
ViennaRNA page, /training/local-ai-tools/ the local AI workshop."""

import re

from conftest import nodes_of, read
from scripts.check_build import form_handler

PAGE = 'training/index.html'
AI_PAGE = 'training/local-ai-tools/index.html'


def test_the_anchors_michaelwolfinger_com_links_to_exist(site):
    html = read(site / PAGE)
    for anchor in ('viennarna', 'local-ai-tools', 'register'):
        assert f'id="{anchor}"' in html, anchor
    # the old anchor of the workshop section now points on to the workshop's own page
    assert 'href="/training/local-ai-tools/"' in html
    ai = read(site / AI_PAGE)
    for anchor in ('local-ai-tools', 'register-local-ai'):
        assert f'id="{anchor}"' in ai, anchor


def test_no_waitlist_form_is_left(site):
    """Both scheduled courses have dates, so neither collects a waitlist for itself.
    /training/ does carry one for the advanced courses, which have no dates yet."""
    html = read(site / PAGE)
    assert 'rnaf-waitlist-local-ai-tools' not in html
    assert 'rnaf-waitlist-review' not in html
    waitlists = re.findall(r'<form\b[^>]*/(rnaf-waitlist-[\w-]+)"', html)
    assert waitlists == ['rnaf-waitlist-viennarna'], waitlists
    assert 'rnaf-waitlist-' not in read(site / AI_PAGE)


def test_the_local_ai_registration_form_is_complete(site):
    assert 'rnaf-register-local-ai-tools' not in read(site / PAGE)
    html = read(site / AI_PAGE)
    form, = [f for f in re.findall(r'<form\b.*?</form>', html, re.S)
             if 'rnaf-register-local-ai-tools' in f]
    assert f'action="{form_handler()}/rnaf-register-local-ai-tools"' in form
    assert 'class="form-error" id="register-local-ai-error"' in form
    assert 'name="_honey"' in form
    assert '<input type="hidden" name="cohort" value="2027-02-11" />' in form
    required = set(re.findall(r'name="([^"]+)"[^>]*\srequired[\s/>]', form))
    assert required == LOCAL_AI_REQUIRED, required
    sector = re.search(r'<select[^>]*name="sector"[^>]*>(.*?)</select>', form, re.S).group(1)
    assert [v for v in re.findall(r'value="([^"]*)"', sector) if v] == ['academic', 'industry']
    assert 'EUR 290' in sector and 'EUR 590' in sector
    assert 'hello&#64;rnaforecast.com</a>' in form, 'no fallback address'


# The fields the form-handler requires for rnaf-register-viennarna. A field required
# there but missing here is a form nobody can submit; the reverse is a form that
# accepts what the handler then rejects.
# Billing details are collected after the seat is confirmed, so neither form asks for
# them. The handler still accepts them, so a page cached in a browser keeps working.
REGISTRATION_REQUIRED = {'cohort', 'name', 'email', 'organization', 'sector'}
LOCAL_AI_REQUIRED = REGISTRATION_REQUIRED - {'cohort'}
COHORTS = {'2027-02-08': ('2027-02-08T14:00:00+01:00', '2027-02-09T17:30:00+01:00'),
           '2027-02-18': ('2027-02-18T14:00:00+01:00', '2027-02-19T17:30:00+01:00')}


def test_the_registration_form_is_complete(site):
    html = read(site / PAGE)
    form, = [f for f in re.findall(r'<form\b.*?</form>', html, re.S)
             if 'rnaf-register-viennarna' in f]
    assert f'action="{form_handler()}/rnaf-register-viennarna"' in form
    assert 'class="form-error" id="register-error"' in form
    assert 'name="_honey"' in form
    required = set(re.findall(r'name="([^"]+)"[^>]*\srequired[\s/>]', form))
    assert required == REGISTRATION_REQUIRED, required
    cohort = re.search(r'<select[^>]*name="cohort"[^>]*>(.*?)</select>', form, re.S).group(1)
    assert [v for v in re.findall(r'value="([^"]*)"', cohort) if v] == list(COHORTS)
    sector = re.search(r'<select[^>]*name="sector"[^>]*>(.*?)</select>', form, re.S).group(1)
    assert [v for v in re.findall(r'value="([^"]*)"', sector) if v] == ['academic', 'industry']
    assert 'hello&#64;rnaforecast.com</a>' in form, 'no fallback address'


def test_the_terms_are_on_the_page(site):
    """Price, tax treatment, capacity and cancellation, stated before anyone registers."""
    text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', read(site / PAGE)))
    for phrase in ('EUR 390 for academic and non-profit research institutions',
                   'EUR 790 for companies', '20 % VAT for institutions in Austria',
                   'applicable tax for institutional customers outside Austria',
                   'at most four participants', 'Cancellation is free up to one month',
                   'the full price is due', 'Monday 8 and Tuesday 9 February 2027',
                   'Thursday 18 and Friday 19 February 2027', '14:00 to 17:30',
                   'launch price per participant'):
        assert phrase in text, phrase
    ai = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', read(site / AI_PAGE)))
    for phrase in ('EUR 290 for academic and non-profit research institutions',
                   'EUR 590 for companies', '20 % VAT for institutions in Austria',
                   'Thursday 11 February 2027', '14:00 to 18:00',
                   'at most twelve participants', 'Cancellation is free up to one month'):
        # the page text is curated by hand; the hero may carry a term in sentence case
        assert phrase.lower() in ai.lower(), phrase
    assert 'in the week of 7 December' not in text
    assert 'New York' not in text


def test_the_base_module_carries_its_offer(site):
    courses = {c['@id']: c for c in nodes_of(site / PAGE, 'Course')}
    assert set(courses) == {'https://rnaforecast.com/training/#viennarna'}
    base = courses['https://rnaforecast.com/training/#viennarna']
    offers = {o['name']: o for o in base['offers']}
    assert {n: o['price'] for n, o in offers.items()} == {
        'Academic launch price': '390', 'Industry launch price': '790'}
    for o in offers.values():
        assert (o['priceCurrency'], o['category']) == ('EUR', 'Paid')
        assert o['priceSpecification']['valueAddedTaxIncluded'] is False
    instances = base['hasCourseInstance']
    assert [(i['startDate'], i['endDate']) for i in instances] == list(COHORTS.values())
    assert all(i['maximumAttendeeCapacity'] == 4 for i in instances)
    for course in courses.values():
        assert course['provider']['@id'] == 'https://rnaforecast.com/#organization'


def test_the_local_ai_workshop_carries_its_offer(site):
    courses = {c['@id']: c for c in nodes_of(site / AI_PAGE, 'Course')}
    assert set(courses) == {'https://rnaforecast.com/training/local-ai-tools/#course'}
    ai, = courses.values()
    assert {o['name']: o['price'] for o in ai['offers']} == {
        'Academic launch price': '290', 'Industry launch price': '590'}
    for o in ai['offers']:
        assert o['priceSpecification']['valueAddedTaxIncluded'] is False
    instance, = ai['hasCourseInstance']
    assert (instance['startDate'], instance['endDate']) == (
        '2027-02-11T14:00:00+01:00', '2027-02-11T18:00:00+01:00')
    assert instance['maximumAttendeeCapacity'] == 12
    for course in courses.values():
        assert course['provider']['@id'] == 'https://rnaforecast.com/#organization'


def test_the_confirmation_page_is_unlisted(site):
    html = read(site / 'waitlist' / 'index.html')
    assert 'noindex' in html
    assert 'waitlist' not in read(site / 'sitemap.xml')


def test_the_handler_setting_rewrites_every_form():
    """Content writes the production handler; a preview is one setting away."""
    from plugins.semantics import route_forms
    html = ('<form action="https://forms.rnaforecast.com/rnaf-contact">'
            '<form action="https://forms.rnaforecast.com/rnaf-waitlist-viennarna">')
    routed, count = route_forms(html, 'https://form-handler-preview.example.workers.dev/')
    assert count == 2
    assert 'action="https://form-handler-preview.example.workers.dev/rnaf-contact"' in routed
    assert 'action="https://form-handler-preview.example.workers.dev/rnaf-waitlist-viennarna"' in routed
    same, count = route_forms(html, 'https://forms.rnaforecast.com')
    assert same == html and count == 0
