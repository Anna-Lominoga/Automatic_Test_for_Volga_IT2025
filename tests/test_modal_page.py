import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.modal_page import ModalPage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Headless режим ВКЛЮЧЕН
    chrome_options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    yield driver
    driver.quit()

@allure.epic("UI Automation")
@allure.feature("Popups Page")
def test_alert_popup(driver):
    modal_page = ModalPage(driver)
    modal_page.open()
    modal_page.click_alert_popup()

    alert_text = modal_page.get_alert_text()
    assert alert_text == "Hi there, pal!", f"Ожидаемый текст алерта: 'Hi there, pal!', получен: '{alert_text}'"
    modal_page.accept_alert()

def test_confirm_popup_ok(driver):
    modal_page = ModalPage(driver)
    modal_page.open()
    modal_page.click_confirm_popup()

    alert_text = modal_page.get_alert_text()
    assert alert_text == "OK or Cancel, which will it be?", f"Ожидаемый текст алерта: 'OK or Cancel, which will it be?', получен: '{alert_text}'"
    modal_page.accept_alert()

    result_text = modal_page.get_confirm_result_text()
    assert result_text == "OK it is!", f"Ожидаемый результат: 'OK it is!', получен: '{result_text}'"

def test_confirm_popup_cancel(driver):
    modal_page = ModalPage(driver)
    modal_page.open()
    modal_page.click_confirm_popup()

    alert_text = modal_page.get_alert_text()
    assert alert_text == "OK or Cancel, which will it be?", f"Ожидаемый текст алерта: 'OK or Cancel, which will it be?', получен: '{alert_text}'"
    modal_page.dismiss_alert()

    result_text = modal_page.get_confirm_result_text()
    assert result_text == "Cancel it is!", f"Ожидаемый результат: 'Cancel it is!', получен: '{result_text}'"

def test_prompt_popup_with_input(driver):
    modal_page = ModalPage(driver)
    modal_page.open()
    modal_page.click_prompt_popup()

    prompt_text = modal_page.get_alert_text()
    assert prompt_text == "Hi there, what's your name?", f"Ожидаемый текст алерта: 'Hi there, what's your name?', получен: '{prompt_text}'"

    input_text = "Alice"
    modal_page.send_keys_to_prompt(input_text)

    result_text = modal_page.get_prompt_result_text()
    assert result_text == f"Nice to meet you, {input_text}!", f"Ожидаемый результат: 'Nice to meet you, {input_text}!', получен: '{result_text}'"

def test_prompt_popup_no_input_cancel(driver):
    modal_page = ModalPage(driver)
    modal_page.open()
    modal_page.click_prompt_popup()

    prompt_text = modal_page.get_alert_text()
    assert prompt_text == "Hi there, what's your name?", f"Ожидаемый текст алерта: 'Hi there, what's your name?', получен: '{prompt_text}'"

    modal_page.dismiss_alert()

    result_text = modal_page.get_prompt_result_text()
    assert result_text == "Fine, be that way...", f"Ожидаемый результат: 'Fine, be that way...', получен: '{result_text}'"

def test_prompt_popup_no_input_ok(driver):
    modal_page = ModalPage(driver)
    modal_page.open()
    modal_page.click_prompt_popup()

    prompt_text = modal_page.get_alert_text()
    assert prompt_text == "Hi there, what's your name?", f"Ожидаемый текст алерта: 'Hi there, what's your name?', получен: '{prompt_text}'"

    modal_page.send_keys_to_prompt("")

    result_text = modal_page.get_prompt_result_text()
    assert result_text == "Fine, be that way...", f"Ожидаемый результат: 'Fine, be that way...', получен: '{result_text}'"