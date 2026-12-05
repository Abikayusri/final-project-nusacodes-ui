import re

import pytest
from playwright.sync_api import sync_playwright

from utils.config import SLOW_MO

# Google ads (incl. full-screen vignettes) cover the page and intercept clicks.
AD_HOSTS = re.compile(r"googlesyndication|doubleclick|googleadservices|adservice\.google|fundingchoicesmessages")

@pytest.fixture
def page():
    with sync_playwright() as page:
        browser = page.chromium.launch(
            channel="chromium", headless=False, slow_mo=SLOW_MO
        )
        context = browser.new_context()
        context.route(AD_HOSTS, lambda route: route.abort())

        page = browser.new_page()
        yield page
        browser.close()
