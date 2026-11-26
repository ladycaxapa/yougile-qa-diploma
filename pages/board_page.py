from selenium.webdriver.common.by import By
from pages.base_page import BasePage, Locator


class BoardPage(BasePage):
    MAIN_CONTENT: Locator = (By.TAG_NAME, "body")
    LEFT_SIDEBAR: Locator = (
        By.CSS_SELECTOR,
        "aside, nav, [class*='sidebar' i], [class*='menu' i]",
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

    def clear_session_and_reload(self) -> None:
        self.driver.delete_all_cookies()
        self.driver.execute_script("window.localStorage.clear();")
        self.driver.execute_script("window.sessionStorage.clear();")
        self.driver.refresh()
