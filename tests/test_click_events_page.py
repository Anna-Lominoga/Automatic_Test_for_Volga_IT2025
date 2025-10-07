import pytest
import allure  # <-- 1. Импорт allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.click_page import ClickPage

@pytest.fixture(scope="function")
def driver():
    """
    Фикстура Pytest для инициализации и закрытия драйвера Chrome (в "headless" режиме).
    """
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # <-- 2. Headless ВКЛЮЧЕН
    chrome_options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    yield driver
    driver.quit()

@allure.epic("UI Automation")
@allure.feature("Click Events Page")
def test_animal_sounds(driver):
    """
    Тест, который проверяет звуки животных на странице "Click Events".
    """
    click_page = ClickPage(driver)
    click_page.open()

    with allure.step("Тест Cat: Кликаем Cat и проверяем 'Meow!'"):
        click_page.click_cat_button()
        assert "Meow!" in click_page.get_display_text()

    with allure.step("Тест Dog: Кликаем Dog и проверяем 'Woof!'"):
        click_page.click_dog_button()
        assert "Woof!" in click_page.get_display_text()

    with allure.step("Тест Pig: Кликаем Pig и проверяем 'Oink!'"):
        click_page.click_pig_button()
        assert "Oink!" in click_page.get_display_text()

    with allure.step("Тест Cow: Кликаем Cow и проверяем 'Moo!'"):
        click_page.click_cow_button()
        assert "Moo!" in click_page.get_display_text()

    print("Все тесты для Click Events успешно пройдены!")

