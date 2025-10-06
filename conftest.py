import pytest
import allure
from allure_commons.types import AttachmentType

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Фикстура Pytest для создания отчетов Allure.
    Делает скриншот и прикрепляет его к отчету, если тест падает.
    """
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        if "driver" in item.fixturenames:
            driver = item.funcargs["driver"]
            allure.attach(
                driver.get_screenshot_as_png(),
                name="screenshot",
                attachment_type=AttachmentType.PNG
            )
