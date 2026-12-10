"""The training page: stable anchors, a registration form for the scheduled base
module, a waitlist for the course still in preparation, and terms on the page
that match the structured data."""

import re

from conftest import nodes_of, read
from scripts.check_build import form_handler

PAGE = 'training/index.html'


def test_the_anchors_michaelwolfinger_com_links_to_exist(site):
    html = read(site / PAGE)
    for anchor in ('viennarna', 'local-ai-tools', 'waitlist', 'register'):
        assert f'id="{anchor}"' in html, anchor


WAITLIST_SELECTS = {
    'role': ['experimental-lab', 'computational-group', 'biotech-industry',
             'doctoral-programme', 'tool-developer', 'other'],
    'format': ['remote', 'on-site', 'either'],
    'group': ['just-me', '2-5', '6-12', 'more-than-12'],
}


def test_each_waitlist_form_is_complete(site):
    html = read(site / PAGE)
    forms = [f for f in re.findall(r'<form\b.*?</form>', html, re.S) if 'rnaf-waitlist-' in f]
    assert len(forms) == 1
    topics = set()
    for form in forms:
        topic = re.search(r'name="topic" value="([^"]+)"', form).group(1)
        topics.add(topic)
        assert f'action="{form_handler()}/rnaf-waitlist-{topic}"' in form
        # The handler redirects back to this id on a rejected post.
        assert f'class="form-error" id="{topic}-error"' in form
        assert 'name="_honey"' in form
        assert 'type="email"' in form and 'required' in form
        # one required field, the address; everything else is optional and
        # an enum, so the list can be sorted without reading free text
        assert len(re.findall(r'\srequired[\s/>]', form)) == 1, 'only the address is required'
        for name, values in WAITLIST_SELECTS.items():
            select = re.search(rf'<select[^>]*name="{name}"[^>]*>(.*?)</select>', form, re.S)
            assert select, f'no <select name="{name}">'
            assert re.findall(r'value="([^"]+)"', select.group(1)) == values
            assert 'required' not in select.group(0)
        for name in ('name', 'organization'):
            assert re.search(rf'<input[^>]*name="{name}"[^>]*>', form)
        # FormSubmit's options are gone with FormSubmit; the handler owns them.
        assert not re.search(r'name="_(next|subject|template|autoresponse|captcha)"', form)
        assert 'hello&#64;rnaforecast.com</a>' in form, 'no fallback address'
    assert topics == {'local-ai-tools'}


# The fields the form-handler requires for rnaf-register-viennarna. A field required
# there but missing here is a form nobody can submit; the reverse is a form that
# accepts what the handler then rejects.
REGISTRATION_REQUIRED = {'cohort', 'name', 'email', 'organization', 'sector', 'vat_id',
                         'billing'}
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
    assert 'in the week of 7 December' not in text
    assert 'New York' not in text


def test_the_base_module_carries_its_offer(site):
    courses = {c['@id']: c for c in nodes_of(site / PAGE, 'Course')}
    assert set(courses) == {'https://rnaforecast.com/training/#viennarna',
                            'https://rnaforecast.com/training/#local-ai-tools'}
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
    ai = courses['https://rnaforecast.com/training/#local-ai-tools']
    assert 'offers' not in ai and 'hasCourseInstance' not in ai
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
