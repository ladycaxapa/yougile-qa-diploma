from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from config.settings import Settings
from pages.base_page import BasePage, Locator


class LoginPage(BasePage):
    MAIN_URL: str = Settings.BASE_URL
    URL: str = f"{Settings.BASE_URL}/team/"
    MAIN_LOGIN_BTN: Locator = (
        By.XPATH,
        "//a[contains(., 'Войти')] | //button[contains(., 'Войти')]",
    )
    EMAIL_INPUT: Locator = (
        By.CSS_SELECTOR,
        "input[type='email'], input[name='email']",
    )
    PASSWORD_INPUT: Locator = (
        By.CSS_SELECTOR,
        "input[type='password'], input[name='password']",
    )
    WORKSPACE_PANEL: Locator = (
        By.CSS_SELECTOR,
        "aside, nav, [class*='sidebar' i], [class*='menu' i]",
    )

    def open_main_and_click_login(self) -> None:
        self.open(self.MAIN_URL)
        self.click(self.MAIN_LOGIN_BTN)

    def open_login_page(self) -> None:
        self.open(self.URL)

    def login(
        self,
        email: str = Settings.EMAIL,
        password: str = Settings.PASSWORD,
    ) -> None:
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password + Keys.ENTER)

    def is_logged_in(self) -> bool:
        return self.is_visible(self.WORKSPACE_PANEL)

    def is_login_form_displayed(self) -> bool:
        return self.is_visible(self.EMAIL_INPUT)
