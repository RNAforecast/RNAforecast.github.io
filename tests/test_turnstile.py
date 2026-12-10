"""Turnstile: every form posting to the handler gets a widget with the action the handler
expects, the script loads once, and a build without a sitekey is unchanged."""

import re

from plugins.semantics import TURNSTILE_ACTIONS, TURNSTILE_SCRIPT, protect_forms
from scripts.check_build import FORMS

FORM = ('<form class="contact-form" method="post" action="https://forms.rnaforecast.com/{id}">'
        '<input class="input" type="email" name="email" required />'
        '<button class="btn" type="submit">Send</button></form>')


def test_every_declared_form_has_an_action():
    """A form the handler knows but the site renders without a widget would be refused
    for everyone once the secret is set."""
    assert set(FORMS) == set(TURNSTILE_ACTIONS)


def test_no_sitekey_leaves_the_page_alone():
    page = FORM.format(id='rnaf-contact')
    assert protect_forms(page, '') == (page, 0)
    assert protect_forms(page, None) == (page, 0)


def test_each_form_gets_its_own_action_before_the_submit_button():
    page = FORM.format(id='rnaf-register-viennarna') + FORM.format(id='rnaf-waitlist-local-ai-tools')
    out, count = protect_forms(page, 'site-key')
    assert count == 2
    assert out.count(TURNSTILE_SCRIPT) == 1, 'the script loads once per page'
    actions = re.findall(r'data-action="([\w-]+)"', out)
    assert actions == ['register', 'waitlist']
    for form in re.findall(r'<form\b.*?</form>', out, re.S):
        assert form.index('cf-turnstile') < form.index('type="submit"')
        assert 'data-sitekey="site-key"' in form
        assert '<noscript>' in form


def test_a_form_posting_elsewhere_is_not_touched():
    page = '<form action="/search"><button type="submit">Go</button></form>'
    assert protect_forms(page, 'site-key') == (page, 0)


def test_protection_is_not_applied_twice():
    once, _ = protect_forms(FORM.format(id='rnaf-contact'), 'site-key')
    twice, count = protect_forms(once, 'site-key')
    assert count == 0 and twice.count('cf-turnstile"') == once.count('cf-turnstile"')
