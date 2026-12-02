from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.remote.webelement import WebElement
from pages.base_page import BasePage, Locator


class BoardPage(BasePage):
    MAIN_CONTENT: Locator = (By.TAG_NAME, "body")
    LEFT_SIDEBAR: Locator = (
        By.CSS_SELECTOR,
        "aside, nav, [class*='sidebar' i], [class*='menu' i]",
    )
    MENU_ITEMS: Locator = (
        By.XPATH,
        "//aside//*[normalize-space(text())!=''] | "
        "//nav//*[normalize-space(text())!=''] | "
        "//*[contains(@class, 'sidebar') or contains(@class, 'menu')]"
        "//*[normalize-space(text())!='']",
    )
    ADD_TASK_BTN: Locator = (
        By.XPATH,
        "//*[contains(text(), 'Добавить задачу') "
        "or contains(text(), '+ Задача')]",
    )
    TASK_TITLE_INPUT: Locator = (
        By.CSS_SELECTOR,
        "textarea, input[placeholder*='задач' i], [contenteditable='true']",
    )

    def get_page_title(self) -> str:
        return self.driver.title

    def get_current_url(self) -> str:
        return self.driver.current_url

    def is_workspace_loaded(self) -> bool:
        return (
            self.is_visible(self.MAIN_CONTENT)
            and "YouGile" in self.driver.title
        )

    def is_sidebar_displayed(self) -> bool:
        return self.is_visible(self.LEFT_SIDEBAR)

    def click_available_menu_items(self, limit: int = 2) -> int:
        items = self.driver.find_elements(*self.MENU_ITEMS)
        clicked: int = 0
        for item in items:
            if item.is_displayed() and item.is_enabled():
                try:
                    item.click()
                    clicked += 1
                    if clicked >= limit:
                        break
                except Exception:
                    continue
        return clicked

    def open_project_by_name(self, project_name: str) -> bool:
        locator: Locator = (
            By.XPATH,
            f"//*[contains(text(), '{project_name}')]",
        )
        if not self.is_visible(locator):
            return False
        self.click(locator)
        return True

    def create_task_if_board_open(self, task_title: str) -> bool:
        if not self.is_visible(self.ADD_TASK_BTN):
            return False
        self.click(self.ADD_TASK_BTN)
        title_field: WebElement = self.find(self.TASK_TITLE_INPUT)
        title_field.send_keys(task_title + Keys.ENTER)
        task_locator: Locator = (
            By.XPATH,
            f"//*[contains(text(), '{task_title}')]",
        )
        return self.is_visible(task_locator)

    def clear_session_and_reload(self) -> None:
        self.driver.delete_all_cookies()
        self.driver.execute_script("window.localStorage.clear();")
        self.driver.execute_script("window.sessionStorage.clear();")
        self.driver.refresh()
