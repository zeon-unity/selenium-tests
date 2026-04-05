import pytest
from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver

from pages.form_page import FormPage


@pytest.fixture
def driver():
    driver: WebDriver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_form_positive(driver):
    page = FormPage(driver)

    page.open().enter_name("Alex").enter_password('1234').select_drink(page.MILK).select_drink(
        page.COFFEE).select_color(page.YELLOW).select_automation_by_index(1).enter_email("hey@gmail.com") \
        .enter_message(page.find_longest_word_from_automation_tools_list()).submit()

    assert page.get_alert_text() == "Message received!"

