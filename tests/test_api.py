from typing import Any, Callable, Dict
import allure
from requests import Response
from api.yougile_api import YouGileAPI
from config.settings import Settings


@allure.feature("API YouGile")
class TestYouGileAPI:

    @allure.title("Получение ID компании по логину и паролю")
    def test_get_company_id(self) -> None:
        client = YouGileAPI()
        response: Response = client.get_companies(
            Settings.EMAIL,
            Settings.PASSWORD,
        )

        assert response.status_code == 200
        body: Dict[str, Any] = response.json()
        assert "content" in body
        assert len(body["content"]) > 0
        assert "id" in body["content"][0]

    @allure.title("Создание нового проекта")
    def test_create_project(
        self,
        api_client: YouGileAPI,
        project_cleanup: Callable[[str], None],
    ) -> None:
        title: str = "Автотест проект API"
        response: Response = api_client.create_project(title)

        assert response.status_code == 201
        project_id: str = response.json().get("id", "")
        assert project_id != ""
        project_cleanup(project_id)

    @allure.title("Получение информации о проекте по ID")
    def test_get_project_by_id(
        self,
        api_client: YouGileAPI,
        project_cleanup: Callable[[str], None],
    ) -> None:
        title: str = "Проект для проверки GET"
        create_resp: Response = api_client.create_project(title)
        assert create_resp.status_code == 201
        project_id: str = create_resp.json()["id"]
        project_cleanup(project_id)

        get_resp: Response = api_client.get_project(project_id)
        assert get_resp.status_code == 200
        body: Dict[str, Any] = get_resp.json()
        assert body["id"] == project_id
        assert title in body["title"]

    @allure.title("Ошибка создания проекта без токена авторизации")
    def test_create_project_without_token(self) -> None:
        client = YouGileAPI()
        response: Response = client.create_project(
            "Проект без токена",
            use_auth=False,
        )

        assert response.status_code == 401

    @allure.title("Ошибка создания проекта с пустым названием")
    def test_create_project_empty_title(self, api_client: YouGileAPI) -> None:
        response: Response = api_client.create_project("")

        assert response.status_code == 400
