import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.click_page import ClickPage  # Импортируем класс ClickPage
import time

@pytest.fixture(scope="module")
def driver():
    """
    Фикстура Pytest для инициализации и закрытия драйвера Chrome (в "видимом" режиме).
    """
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Запуск в Headless режиме
    chrome_options.add_argument("--window-size=1920,1080")  # Задаем размер окна

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    yield driver
    driver.quit()

def test_animal_sounds(driver):
    """
    Тест, который проверяет звуки животных на странице "Click Events".
    """
    click_page = ClickPage(driver)
    click_page.open()

    # Тест 1: Клик по кнопке "Cat"
    click_page.click_cat_button()
    time.sleep(1) # Небольшая задержка для визуализации
    assert "Meow!" in click_page.get_display_text()
    print("Кнопка 'Cat' работает, текст 'Meow!' отображен.")

    # Тест 2: Клик по кнопке "Dog"
    click_page.click_dog_button()
    time.sleep(1) # Небольшая задержка для визуализации
    assert "Woof!" in click_page.get_display_text()
    print("Кнопка 'Dog' работает, текст 'Woof!' отображен.")

    # Тест 3: Клик по кнопке "Pig"
    click_page.click_pig_button()
    time.sleep(1) # Небольшая задержка для визуализации
    assert "Oink!" in click_page.get_display_text()
    print("Кнопка 'Pig' работает, текст 'Oink!' отображен.")

    # Тест 4: Клик по кнопке "Cow"
    click_page.click_cow_button()
    time.sleep(1) # Небольшая задержка для визуализации
    assert "Moo!" in click_page.get_display_text()
    print("Кнопка 'Cow' работает, текст 'Moo!' отображен.")

    print("Все тесты для Click Events успешно пройдены!")
