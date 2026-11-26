import allure
from selenium.webdriver.remote.webdriver import WebDriver
from config.settings import Settings
from pages.board_page import BoardPage
from pages.login_page import LoginPage


@allure.feature("UI YouGile")
class TestYouGileUI:

    @allure.title("UI-01: Отображение формы авторизации")
    def test_open_login_page(self, driver: WebDriver) -> None:
        login_page = LoginPage(driver)
        login_page.open_login_page()

        assert login_page.is_login_form_displayed()

    @allure.title("UI-02: Успешная авторизация пользователя")
    def test_successful_login(self, driver: WebDriver) -> None:
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(Settings.EMAIL, Settings.PASSWORD)

        assert login_page.is_logged_in()

    @allure.title("UI-03: Загрузка рабочего пространства после входа")
    def test_workspace_loaded(self, logged_in_driver: WebDriver) -> None:
        board_page = BoardPage(logged_in_driver)

        assert board_page.is_workspace_loaded()

    @allure.title("UI-04: Отображение панели навигации и проектов")
    def test_sidebar_displayed(self, logged_in_driver: WebDriver) -> None:
        board_page = BoardPage(logged_in_driver)

        assert board_page.is_sidebar_displayed()
        assert "/team" in board_page.get_current_url()

    @allure.title("UI-05: Завершение сессии и возврат на форму входа")
    def test_logout_session(self, logged_in_driver: WebDriver) -> None:
        board_page = BoardPage(logged_in_driver)
        board_page.clear_session_and_reload()

        login_page = LoginPage(logged_in_driver)
        assert login_page.is_login_form_displayed()
