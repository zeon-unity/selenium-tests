from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class FormPage(BasePage):
    URL = "https://practice-automation.com/form-fields/"
    NAME = (By.ID, "name-input")
    PASSWORD = (By.XPATH, '//*[@id="feedbackForm"]/label[2]/input')
    MILK = (By.ID, "drink2")
    COFFEE = (By.ID, "drink3")
    YELLOW = (By.ID, "color3")
    AUTOMATION = (By.ID, "automation")
    EMAIL = (By.CSS_SELECTOR, "#email")
    TOOLS_FOR_AUTOMATION = (By.XPATH, '//*[@id="feedbackForm"]/ul')
    MESSAGE = (By.ID, "message")
    SUBMIT = (By.ID, "submit-btn")

    def open(self):
        self.driver.get(self.URL)
        return self

    def enter_name(self, name):
        self.enter_text(self.NAME, name)
        return self

    def enter_password(self, password):
        self.enter_text(self.PASSWORD, password)
        return self

    def select_drink(self, drink_locator):
        self.click(drink_locator)
        return self

    def select_color(self, color_locator):
        self.click(color_locator)
        return self

    def select_automation_by_index(self, index):
        select = Select(self.wait_visible(self.AUTOMATION))
        select.select_by_index(index)
        return self

    def enter_email(self, email):
        self.enter_text(self.EMAIL, email)
        return self

    def find_longest_word_from_automation_tools_list(self):
        ul_element = self.driver.find_element(*self.TOOLS_FOR_AUTOMATION)
        li_items = ul_element.find_elements(By.TAG_NAME, "li")
        longest_word = max([element.text for element in li_items], key=len)
        return longest_word

    def enter_message(self, message):
        self.enter_text(self.MESSAGE, message)
        return self

    def submit(self):
        self.click(self.SUBMIT)
        return self

    def name_is_filled(self):
        return self.driver.find_element(*self.NAME).get_attribute("value") != ""
