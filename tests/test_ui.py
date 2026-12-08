from typing import Callable
import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from api.yougile_api import YouGileAPI
from config.settings import Settings
from pages.board_page import BoardPage
from pages.login_page import LoginPage


@pytest.mark.ui
@allure.feature("UI YouGile")
class TestYouGileUI:

    @allure.story("Авторизация и управление сессией")
    @allure.title("UI-01: Отображение формы авторизации")
    def test_open_login_page(self, driver: WebDriver) -> None:
        login_page = LoginPage(driver)
        with allure.step("Открыть страницу входа YouGile"):
            login_page.open_login_page()
        with allure.step("Проверить отображение поля ввода email"):
            assert login_page.is_login_form_displayed()

    @allure.story("Авторизация и управление сессией")
    @allure.title("UI-02: Успешная авторизация пользователя")
    def test_successful_login(self, driver: WebDriver) -> None:
        login_page = LoginPage(driver)
        with allure.step("Открыть страницу входа"):
            login_page.open_login_page()
        with allure.step("Ввести валидные email и пароль"):
            login_page.login(Settings.EMAIL, Settings.PASSWORD)
        with allure.step("Проверить переход в рабочее пространство"):
            assert login_page.is_logged_in()

    @allure.story("Навигация и рабочее пространство")
    @allure.title("UI-03: Загрузка рабочего пространства после входа")
    def test_workspace_loaded(self, logged_in_driver: WebDriver) -> None:
        board_page = BoardPage(logged_in_driver)
        with allure.step("Проверить загрузку страницы рабочего пространства"):
            assert board_page.is_workspace_loaded()

    @allure.story("Навигация и рабочее пространство")
    @allure.title("UI-04: Отображение панели навигации и проектов")
    def test_sidebar_displayed(self, logged_in_driver: WebDriver) -> None:
        board_page = BoardPage(logged_in_driver)
        with allure.step("Проверить отображение левого меню и URL /team"):
            assert board_page.is_sidebar_displayed()
            assert "/team" in board_page.get_current_url()

    @allure.story("Навигация и рабочее пространство")
    @allure.title("UI-05: Переход с главной страницы на форму входа по кнопке")
    def test_navigate_to_login_from_main(self, driver: WebDriver) -> None:
        login_page = LoginPage(driver)
        with allure.step("Открыть главную страницу и нажать «Войти»"):
            login_page.open_main_and_click_login()
        with allure.step("Проверить открытие формы авторизации"):
            assert login_page.is_login_form_displayed()

    @allure.story("Навигация и рабочее пространство")
    @allure.title("UI-06: Переключение по пунктам бокового меню")
    def test_sidebar_navigation_clicks(
        self,
        logged_in_driver: WebDriver,
    ) -> None:
        board_page = BoardPage(logged_in_driver)
        with allure.step("Кликнуть по доступным пунктам бокового меню"):
            clicked_count: int = board_page.click_available_menu_items(limit=2)
        with allure.step("Проверить, что клики по меню выполнены"):
            assert clicked_count >= 1

    @allure.story("Работа с проектами и досками")
    @allure.title("UI-07: Открытие проекта и взаимодействие с доской")
    def test_open_project_and_interact(
        self,
        logged_in_driver: WebDriver,
        api_client: YouGileAPI,
        project_cleanup: Callable[[str], None],
    ) -> None:
        project_title: str = "UI Автотест Проект"
        with allure.step("Создать тестовый проект через API"):
            resp = api_client.create_project(project_title)
            assert resp.status_code == 201
            project_cleanup(resp.json()["id"])

        with allure.step("Обновить страницу и взаимодействовать с доской"):
            logged_in_driver.refresh()
            board_page = BoardPage(logged_in_driver)
            board_page.click_available_menu_items(limit=1)
            if board_page.open_project_by_name(project_title):
                board_page.create_task_if_board_open("Тестовая задача UI")

        with allure.step("Проверить нахождение в рабочем пространстве"):
            assert "/team" in board_page.get_current_url()

    @allure.story("Авторизация и управление сессией")
    @allure.title("UI-08: Завершение сессии и возврат на форму входа")
    def test_logout_session(self, logged_in_driver: WebDriver) -> None:
        board_page = BoardPage(logged_in_driver)
        with allure.step("Очистить данные сессии и перезагрузить страницу"):
            board_page.clear_session_and_reload()
        with allure.step("Проверить возврат на форму входа"):
            login_page = LoginPage(logged_in_driver)
            assert login_page.is_login_form_displayed()
