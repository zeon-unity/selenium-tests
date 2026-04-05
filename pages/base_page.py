from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.remote.webelement import WebElement

class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def wait_visible(self, locator):
        element: WebElement = self.wait.until(EC.visibility_of_element_located(locator))
        return element

    def wait_clickable(self, locator):
        element: WebElement =  self.wait.until(EC.element_to_be_clickable(locator))
        return element

    def enter_text(self, locator, text:str):
        field = self.wait_visible(locator)
        field.send_keys(text)
        return self

    def click(self, locator):
        self.wait_clickable(locator).click()
        return self

    def get_alert_text(self):
        alert = self.wait.until(EC.alert_is_present())
        text = alert.text
        return text
