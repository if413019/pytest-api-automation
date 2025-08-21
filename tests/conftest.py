import pytest
import allure
from utils.api_client import APIClient

@pytest.fixture(scope="session")
def api_client():
    return APIClient()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        allure.attach(
            name="Failure Details",
            body=str(rep.longrepr),
            attachment_type=allure.attachment_type.TEXT
        )