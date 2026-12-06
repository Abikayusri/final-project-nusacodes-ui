import pytest
import allure

from fixtures.browser import *
from fixtures.actions import *
from fixtures.components import *


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    page = item.funcargs.get("page")
    if report.when == "call" and report.failed and page:
        try:
            allure.attach(
                page.screenshot(), name="screenshot", attachment_type=allure.attachment_type.PNG
            )
        except Exception:
            pass