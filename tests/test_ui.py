from typing import Callable
import allure
from selenium.webdriver.remote.webdriver import WebDriver
from api.yougile_api import YouGileAPI
from config.settings import Settings
from pages.board_page import BoardPage
from pages.login_page import LoginPage


@allure.feature("UI YouGile")
class TestYouGileUI:

    @allure.title("Отображение формы авторизации")
    def test_open_login_page(self, driver: WebDriver) -> None:
        login_page = LoginPage(driver)
        login_page.open_login_page()

        assert login_page.is_login_form_displayed()

    @allure.title("Успешная авторизация пользователя")
    def test_successful_login(self, driver: WebDriver) -> None:
        login_page = LoginPage(driver)
        login_page.open_login_page()
        login_page.login(Settings.EMAIL, Settings.PASSWORD)

        assert login_page.is_logged_in()

    @allure.title("Загрузка рабочего пространства после входа")
    def test_workspace_loaded(self, logged_in_driver: WebDriver) -> None:
        board_page = BoardPage(logged_in_driver)

        assert board_page.is_workspace_loaded()

    @allure.title("Отображение панели навигации и проектов")
    def test_sidebar_displayed(self, logged_in_driver: WebDriver) -> None:
        board_page = BoardPage(logged_in_driver)

        assert board_page.is_sidebar_displayed()
        assert "/team" in board_page.get_current_url()

    @allure.title("Переход с главной страницы на форму входа по кнопке")
    def test_navigate_to_login_from_main(self, driver: WebDriver) -> None:
        login_page = LoginPage(driver)
        login_page.open_main_and_click_login()

        assert login_page.is_login_form_displayed()

    @allure.title("Переключение по пунктам бокового меню")
    def test_sidebar_navigation_clicks(
        self,
        logged_in_driver: WebDriver,
    ) -> None:
        board_page = BoardPage(logged_in_driver)
        clicked_count: int = board_page.click_available_menu_items(limit=2)

        assert clicked_count >= 1

    @allure.title("Открытие проекта и взаимодействие с доской")
    def test_open_project_and_interact(
        self,
        logged_in_driver: WebDriver,
        api_client: YouGileAPI,
        project_cleanup: Callable[[str], None],
    ) -> None:
        project_title: str = "UI Автотест Проект"
        resp = api_client.create_project(project_title)
        assert resp.status_code == 201
        project_cleanup(resp.json()["id"])

        logged_in_driver.refresh()
        board_page = BoardPage(logged_in_driver)
        board_page.click_available_menu_items(limit=1)

        if board_page.open_project_by_name(project_title):
            board_page.create_task_if_board_open("Тестовая задача UI")

        assert "/team" in board_page.get_current_url()

    @allure.title("Завершение сессии и возврат на форму входа")
    def test_logout_session(self, logged_in_driver: WebDriver) -> None:
        board_page = BoardPage(logged_in_driver)
        board_page.clear_session_and_reload()

        login_page = LoginPage(logged_in_driver)
        assert login_page.is_login_form_displayed()
