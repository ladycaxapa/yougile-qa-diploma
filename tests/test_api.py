from typing import Any, Callable, Dict
import allure
import pytest
from requests import Response
from api.yougile_api import YouGileAPI
from config.settings import Settings


@allure.feature("API YouGile")
@pytest.mark.api
class TestYouGileAPI:

    @allure.story("Авторизация и получение компании")
    @allure.title("API-01: Получение ID компании по логину и паролю")
    def test_get_company_id(self) -> None:
        client = YouGileAPI()
        with allure.step("Отправить запрос на получение списка компаний"):
            response: Response = client.get_companies(
                Settings.EMAIL,
                Settings.PASSWORD,
            )

        with allure.step("Проверить статус 200 и наличие ID компании"):
            assert response.status_code == 200
            body: Dict[str, Any] = response.json()
            assert "content" in body
            assert len(body["content"]) > 0
            assert "id" in body["content"][0]

    @allure.story("Управление проектами")
    @allure.title("API-02: Создание нового проекта")
    def test_create_project(
        self,
        api_client: YouGileAPI,
        project_cleanup: Callable[[str], None],
    ) -> None:
        title: str = "Автотест проект API"
        with allure.step("Отправить запрос на создание проекта"):
            response: Response = api_client.create_project(title)

        with allure.step("Проверить статус 201 и сохранение ID проекта"):
            assert response.status_code == 201
            project_id: str = response.json().get("id", "")
            assert project_id != ""
            project_cleanup(project_id)

    @allure.story("Управление проектами")
    @allure.title("API-03: Получение информации о проекте по ID")
    def test_get_project_by_id(
        self,
        api_client: YouGileAPI,
        project_cleanup: Callable[[str], None],
    ) -> None:
        title: str = "Проект для проверки GET"
        with allure.step("Создать тестовый проект через API"):
            create_resp: Response = api_client.create_project(title)
            assert create_resp.status_code == 201
            project_id: str = create_resp.json()["id"]
            project_cleanup(project_id)

        with allure.step("Получить данные созданного проекта по ID"):
            get_resp: Response = api_client.get_project(project_id)

        with allure.step("Проверить статус 200 и совпадение данных"):
            assert get_resp.status_code == 200
            body: Dict[str, Any] = get_resp.json()
            assert body["id"] == project_id
            assert title in body["title"]

    @allure.story("Негативные проверки проектов")
    @allure.title("API-04: Ошибка создания проекта без токена авторизации")
    def test_create_project_without_token(self) -> None:
        client = YouGileAPI()
        with allure.step("Отправить POST-запрос без заголовка Authorization"):
            response: Response = client.create_project(
                "Проект без токена",
                use_auth=False,
            )

        with allure.step("Проверить код ответа 401 Unauthorized"):
            assert response.status_code == 401

    @allure.story("Негативные проверки проектов")
    @allure.title("API-05: Ошибка создания проекта с пустым названием")
    def test_create_project_empty_title(self, api_client: YouGileAPI) -> None:
        with allure.step("Отправить запрос с пустым полем title"):
            response: Response = api_client.create_project("")

        with allure.step("Проверить код ответа 400 Bad Request"):
            assert response.status_code == 400
