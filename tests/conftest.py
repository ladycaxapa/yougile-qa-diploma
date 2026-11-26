from typing import Callable, Generator, List
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.remote.webdriver import WebDriver
from api.yougile_api import YouGileAPI
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def api_client() -> YouGileAPI:
    client = YouGileAPI()
    client.authorize()
    return client


@pytest.fixture()
def project_cleanup(api_client: YouGileAPI) -> Generator[Callable[[str], None], None, None]:
    created_ids: List[str] = []

    def _register(project_id: str) -> None:
        created_ids.append(project_id)

    yield _register

    for project_id in created_ids:
        api_client.delete_project(project_id)


@pytest.fixture()
def driver() -> Generator[WebDriver, None, None]:
    options = Options()
    options.add_argument("--window-size=1920,1080")
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture()
def logged_in_driver(driver: WebDriver) -> WebDriver:
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.login()
    assert login_page.is_logged_in(), "Не удалось войти в аккаунт YouGile"
    return driver
