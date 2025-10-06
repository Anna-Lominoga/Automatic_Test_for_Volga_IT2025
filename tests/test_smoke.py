import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

@pytest.fixture(scope="module")
def driver():
    """
    Фикстура Pytest для инициализации и закрытия драйвера Chrome.
    """
    # Настраиваем опции Chrome для "headless" режима
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Запуск без GUI
    chrome_options.add_argument("--window-size=1920,1080") # Задаем размер окна

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    # driver.maximize_window()  # Убираем maximize_window в headless режиме
    yield driver
    driver.quit()

def test_open_google_com(driver):
    driver.get("https://www.google.com")
    assert "Google" in driver.title
    print(f"\nТест 'open_google_com' успешно выполнен. Заголовок страницы: {driver.title}")
