from typing import Any, Dict, List, Optional
import allure
import requests
from requests import Response
from config.settings import Settings


class YouGileAPI:
    def __init__(self, base_url: str = Settings.API_URL) -> None:
        self.base_url: str = base_url
        self.token: Optional[str] = None

    def _get_headers(self, use_auth: bool = True) -> Dict[str, str]:
        headers: Dict[str, str] = {"Content-Type": "application/json"}
        if use_auth and self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers

    @allure.step("Получить список компаний пользователя")
    def get_companies(self, email: str, password: str) -> Response:
        url: str = f"{self.base_url}/auth/companies"
        payload: Dict[str, str] = {"login": email, "password": password}
        return requests.post(
            url,
            json=payload,
            headers=self._get_headers(use_auth=False),
            timeout=Settings.TIMEOUT,
        )

    @allure.step("Получить список существующих API-ключей")
    def get_existing_keys(
        self,
        email: str,
        password: str,
        company_id: str,
    ) -> Response:
        url: str = f"{self.base_url}/auth/keys/get"
        payload: Dict[str, str] = {
            "login": email,
            "password": password,
            "companyId": company_id,
        }
        return requests.post(
            url,
            json=payload,
            headers=self._get_headers(use_auth=False),
            timeout=Settings.TIMEOUT,
        )

    @allure.step("Создать новый API-токен")
    def create_token(
        self,
        email: str,
        password: str,
        company_id: str,
    ) -> Response:
        url: str = f"{self.base_url}/auth/keys"
        payload: Dict[str, str] = {
            "login": email,
            "password": password,
            "companyId": company_id,
        }
        return requests.post(
            url,
            json=payload,
            headers=self._get_headers(use_auth=False),
            timeout=Settings.TIMEOUT,
        )

    @allure.step("Авторизоваться и получить рабочий Bearer-токен")
    def authorize(
        self,
        email: str = Settings.EMAIL,
        password: str = Settings.PASSWORD,
    ) -> str:
        comp_resp: Response = self.get_companies(email, password)
        company_id: str = comp_resp.json()["content"][0]["id"]

        keys_resp: Response = self.get_existing_keys(
            email,
            password,
            company_id,
        )
        if keys_resp.status_code == 200:
            keys_list: List[Dict[str, Any]] = keys_resp.json()
            for item in keys_list:
                if not item.get("deleted") and item.get("key"):
                    self.token = str(item["key"])
                    return self.token

        token_resp: Response = self.create_token(email, password, company_id)
        self.token = str(token_resp.json()["key"])
        return self.token

    @allure.step("Создать проект '{title}' через API")
    def create_project(self, title: str, use_auth: bool = True) -> Response:
        url: str = f"{self.base_url}/projects"
        payload: Dict[str, Any] = {"title": title}
        return requests.post(
            url,
            json=payload,
            headers=self._get_headers(use_auth=use_auth),
            timeout=Settings.TIMEOUT,
        )

    @allure.step("Получить проект по ID '{project_id}'")
    def get_project(self, project_id: str, use_auth: bool = True) -> Response:
        url: str = f"{self.base_url}/projects/{project_id}"
        return requests.get(
            url,
            headers=self._get_headers(use_auth=use_auth),
            timeout=Settings.TIMEOUT,
        )

    @allure.step("Удалить тестовый проект '{project_id}'")
    def delete_project(self, project_id: str) -> Response:
        url: str = f"{self.base_url}/projects/{project_id}"
        payload: Dict[str, bool] = {"deleted": True}
        return requests.put(
            url,
            json=payload,
            headers=self._get_headers(use_auth=True),
            timeout=Settings.TIMEOUT,
        )
