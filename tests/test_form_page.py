import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.form_page import FormPage  # Импортируем класс FormPage
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

@pytest.fixture(scope="module")
def driver():
    """
    Фикстура Pytest для инициализации и закрытия драйвера Chrome (в "headless" режиме).
    """
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Запуск без GUI
    chrome_options.add_argument("--window-size=1920,1080")  # Задаем размер окна

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options) # Убираем headless, чтобы ты могла видеть
    yield driver
    driver.quit()

def test_fill_form(driver):
    """
    Тест, который заполняет форму на странице practice-automation.com.
    """
    # 1. Создаем экземпляр класса FormPage, передавая ему драйвер
    form_page = FormPage(driver)

    # 2. Открываем страницу с формой
    form_page.open()

    # Используем явные ожидания (Explicit Waits) для каждого элемента
    wait = WebDriverWait(driver, 10)  # Максимальное время ожидания - 10 секунд

    # 3. Заполняем поля формы
    name_field = wait.until(EC.presence_of_element_located(form_page.NAME_FIELD))
    name_field.send_keys("John Doe")

    email_field = wait.until(EC.presence_of_element_located(form_page.EMAIL_FIELD))
    email_field.send_keys("john.doe@example.com")

    # 4. Выбираем чекбоксы
    water_checkbox = wait.until(EC.element_to_be_clickable(form_page.WATER_CHECKBOX))
    # water_checkbox.click() # Мы не используем .click() напрямую в тесте, а через метод Page Object
    form_page.select_water() # Используем метод Page Object
    coffee_checkbox = wait.until(EC.element_to_be_clickable(form_page.COFFEE_CHECKBOX))
    form_page.select_coffee() # Используем метод Page Object

    # 5. Выбираем радиокнопку
    blue_radio = wait.until(EC.element_to_be_clickable(form_page.BLUE_RADIO))
    form_page.select_blue() # Используем метод Page Object

    # 6. Выбираем опцию в выпадающем списке
    automation_select_element = wait.until(EC.element_to_be_clickable(form_page.AUTOMATION_SELECT))
    automation_select = Select(automation_select_element)
    automation_select.select_by_visible_text("Yes")  # Выбираем опцию "Yes" (или "No", или "Undecided")

    # 7. Получаем текст из раздела "Automation tools" и вставляем его в поле "Message"
    automation_tools_section = wait.until(EC.presence_of_element_located(form_page.AUTOMATION_TOOLS_SECTION))
    automation_tools_text = form_page.get_automation_tools_text()
    message_field = wait.until(EC.presence_of_element_located(form_page.MESSAGE_FIELD))
    message_field.send_keys(automation_tools_text)

    # *** Проверки ДО отправки формы (пока поля заполнены) ***
    assert name_field.get_attribute("value") == "John Doe", "Неправильное имя"
    assert email_field.get_attribute("value") == "john.doe@example.com", "Неправильный email"
    assert water_checkbox.is_selected(), "Чекбокс Water не выбран"
    assert coffee_checkbox.is_selected(), "Чекбокс Coffee не выбран"
    assert blue_radio.is_selected(), "Радиокнопка Blue не выбрана"

    selected_option = automation_select.first_selected_option.text
    assert selected_option == "Yes", "Неправильная опция в выпадающем списке"

    expected_message = "Selenium\nPlaywright\nCypress\nAppium\nKatalon Studio"
    assert message_field.get_attribute("value") == expected_message, "Неправильный текст в поле Message"
    print("\nВсе поля заполнены верно ДО отправки формы.")


    # 7.5 Прокручиваем страницу вниз, чтобы кнопка "Submit" стала видимой
    submit_button = wait.until(EC.element_to_be_clickable(form_page.SUBMIT_BUTTON))
    actions = ActionChains(driver)
    actions.move_to_element(submit_button).perform()

    # 8. Нажимаем кнопку "Submit"
    form_page.click_submit() # Используем метод Page Object, который использует JS click

    # 8.5 Обрабатываем алерт, который появляется после отправки формы
    wait.until(EC.alert_is_present()) # Ждем появления алерта
    alert = driver.switch_to.alert     # Переключаемся на алерт
    print(f"Появился алерт с текстом: {alert.text}")
    assert alert.text == "Message received!", "Текст алерта не соответствует ожидаемому"
    alert.accept()                     # Нажимаем "ОК" на алерте
    print("Алерт закрыт.")

    # 9. Проверка (после отправки формы и закрытия алерта, страница, скорее всего, перезагрузится)
    # Здесь можно добавить проверку, что страница перезагрузилась или появилось какое-то сообщение об успехе.
    # В нашем случае, страница просто перезагружается на пустую форму.
    import time
    time.sleep(3)  # Просто ждем 3 секунды, чтобы ты могла увидеть, что страница перезагрузилась
    print("Тест завершен. Форма была отправлена и алерт обработан.")

