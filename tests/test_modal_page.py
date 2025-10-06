import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.modal_page import ModalPage # Импортируем класс ModalPage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait # Необязательно, если WebDriverWait в Page Object
from selenium.webdriver.common.by import By # Необязательно, если By в Page Object

@pytest.fixture(scope="function") # Изменили scope на "function" для чистоты состояния каждого теста
def driver():
    """
    Фикстура Pytest для инициализации и закрытия драйвера Chrome (в "видимом" режиме).
    Браузер будет запускаться заново для каждого теста в этом файле.
    """
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    yield driver
    driver.quit()

def test_alert_popup(driver):
    """
    Тест: кликаем на "Alert Popup", проверяем текст алерта и принимаем его.
    """
    modal_page = ModalPage(driver)
    modal_page.open()
    modal_page.click_alert_popup()

    alert_text = modal_page.get_alert_text()
    # СКОРРЕКТИРОВАННЫЙ ТЕКСТ АЛЕРТА
    assert alert_text == "Hi there, pal!", f"Ожидаемый текст алерта: 'Hi there, pal!', получен: '{alert_text}'"
    print(f"\nAlert Popup: успешно открылся с текстом: '{alert_text}'")
    modal_page.accept_alert() # Закрываем алерт

def test_confirm_popup_ok(driver):
    """
    Тест: кликаем на "Confirm Popup", проверяем текст алерта, принимаем его (OK),
    затем проверяем текст результата на странице.
    """
    modal_page = ModalPage(driver)
    modal_page.open()
    modal_page.click_confirm_popup()

    alert_text = modal_page.get_alert_text()
    # СКОРРЕКТИРОВАННЫЙ ТЕКСТ АЛЕРТА
    assert alert_text == "OK or Cancel, which will it be?", f"Ожидаемый текст алерта: 'OK or Cancel, which will it be?', получен: '{alert_text}'"
    print(f"Confirm Popup (OK): успешно открылся с текстом: '{alert_text}'")
    modal_page.accept_alert() # Нажимаем OK

    result_text = modal_page.get_confirm_result_text() # Используем новый метод для confirmResult
    # СКОРРЕКТИРОВАННЫЙ ОЖИДАЕМЫЙ РЕЗУЛЬТАТ
    assert result_text == "OK it is!", f"Ожидаемый результат: 'OK it is!', получен: '{result_text}'"
    print(f"Confirm Popup (OK): результат на странице: '{result_text}'")

def test_confirm_popup_cancel(driver):
    """
    Тест: кликаем на "Confirm Popup", проверяем текст алерта, отклоняем его (Cancel),
    затем проверяем текст результата на странице.
    """
    modal_page = ModalPage(driver)
    modal_page.open()
    modal_page.click_confirm_popup()

    alert_text = modal_page.get_alert_text()
    # СКОРРЕКТИРОВАННЫЙ ТЕКСТ АЛЕРТА
    assert alert_text == "OK or Cancel, which will it be?", f"Ожидаемый текст алерта: 'OK or Cancel, which will it be?', получен: '{alert_text}'"
    print(f"Confirm Popup (Cancel): успешно открылся с текстом: '{alert_text}'")
    modal_page.dismiss_alert() # Нажимаем Cancel

    result_text = modal_page.get_confirm_result_text() # Используем новый метод для confirmResult
    # СКОРРЕКТИРОВАННЫЙ ОЖИДАЕМЫЙ РЕЗУЛЬТАТ
    assert result_text == "Cancel it is!", f"Ожидаемый результат: 'Cancel it is!', получен: '{result_text}'"
    print(f"Confirm Popup (Cancel): результат на странице: '{result_text}'")

def test_prompt_popup_with_input(driver): # Переименовал для ясности
    """
    Тест: кликаем на "Prompt Popup", проверяем текст алерта, вводим текст и принимаем его (OK),
    затем проверяем текст результата на странице.
    """
    modal_page = ModalPage(driver)
    modal_page.open()
    modal_page.click_prompt_popup()

    prompt_text = modal_page.get_alert_text()
    # СКОРРЕКТИРОВАННЫЙ ТЕКСТ АЛЕРТА
    assert prompt_text == "Hi there, what's your name?", f"Ожидаемый текст алерта: 'Hi there, what's your name?', получен: '{prompt_text}'"
    print(f"Prompt Popup (with input): успешно открылся с текстом: '{prompt_text}'")

    input_text = "Alice" # Пример вводимого текста
    modal_page.send_keys_to_prompt(input_text) # Отправляем текст и нажимаем OK

    result_text = modal_page.get_prompt_result_text() # Используем новый метод для promptResult
    # СКОРРЕКТИРОВАННЫЙ ОЖИДАЕМЫЙ РЕЗУЛЬТАТ
    assert result_text == f"Nice to meet you, {input_text}!", f"Ожидаемый результат: 'Nice to meet you, {input_text}!', получен: '{result_text}'"
    print(f"Prompt Popup (with input): результат на странице: '{result_text}'")

def test_prompt_popup_no_input_cancel(driver): # Добавил новый тест
    """
    Тест: кликаем на "Prompt Popup", отклоняем его (Cancel),
    затем проверяем текст результата на странице.
    """
    modal_page = ModalPage(driver)
    modal_page.open()
    modal_page.click_prompt_popup()

    prompt_text = modal_page.get_alert_text()
    assert prompt_text == "Hi there, what's your name?", f"Ожидаемый текст алерта: 'Hi there, what's your name?', получен: '{prompt_text}'"
    print(f"Prompt Popup (no input, Cancel): успешно открылся с текстом: '{prompt_text}'")

    modal_page.dismiss_alert() # Нажимаем Cancel без ввода текста

    result_text = modal_page.get_prompt_result_text()
    assert result_text == "Fine, be that way...", f"Ожидаемый результат: 'Fine, be that way...', получен: '{result_text}'"
    print(f"Prompt Popup (no input, Cancel): результат на странице: '{result_text}'")

def test_prompt_popup_no_input_ok(driver): # Добавил новый тест
    """
    Тест: кликаем на "Prompt Popup", ничего не вводим, принимаем его (OK),
    затем проверяем текст результата на странице.
    """
    modal_page = ModalPage(driver)
    modal_page.open()
    modal_page.click_prompt_popup()

    prompt_text = modal_page.get_alert_text()
    assert prompt_text == "Hi there, what's your name?", f"Ожидаемый текст алерта: 'Hi there, what's your name?', получен: '{prompt_text}'"
    print(f"Prompt Popup (no input, OK): успешно открылся с текстом: '{prompt_text}'")

    # Здесь send_keys_to_prompt без текста, но с accept
    modal_page.send_keys_to_prompt("") # Вводим пустую строку и нажимаем OK

    result_text = modal_page.get_prompt_result_text()
    assert result_text == "Fine, be that way...", f"Ожидаемый результат: 'Fine, be that way...', получен: '{result_text}'"
    print(f"Prompt Popup (no input, OK): результат на странице: '{result_text}'")

