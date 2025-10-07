import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.form_page import FormPage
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
    chrome_options.add_argument("--headless")  # Headless режим ВКЛЮЧЕН
    chrome_options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    yield driver
    driver.quit()


@allure.epic("UI Automation")
@allure.feature("Form Fields Page")
def test_fill_form(driver):
    """
    Тест, который заполняет форму на странице practice-automation.com.
    """
    form_page = FormPage(driver)

    with allure.step("Шаг 1: Открываем страницу с формой"):
        form_page.open()

    wait = WebDriverWait(driver, 10)

    with allure.step("Шаг 2: Заполняем Name и Email"):
        name_field = wait.until(EC.presence_of_element_located(form_page.NAME_FIELD))
        name_field.send_keys("John Doe")
        email_field = wait.until(EC.presence_of_element_located(form_page.EMAIL_FIELD))
        email_field.send_keys("john.doe@example.com")

    with allure.step("Шаг 3: Выбираем Чекбоксы (Water, Coffee)"):
        water_checkbox = wait.until(EC.element_to_be_clickable(form_page.WATER_CHECKBOX))
        water_checkbox.click()
        coffee_checkbox = wait.until(EC.element_to_be_clickable(form_page.COFFEE_CHECKBOX))
        coffee_checkbox.click()

    with allure.step("Шаг 4: Выбираем Радиокнопку (Blue)"):
        blue_radio = wait.until(EC.element_to_be_clickable(form_page.BLUE_RADIO))
        blue_radio.click()

    with allure.step("Шаг 5: Выбираем опцию в выпадающем списке"):
        automation_select_element = wait.until(EC.element_to_be_clickable(form_page.AUTOMATION_SELECT))
        automation_select = Select(automation_select_element)
        automation_select.select_by_visible_text("Yes")

    with allure.step("Шаг 6: Получаем текст Automation Tools и вставляем в Message"):
        automation_tools_section = wait.until(EC.presence_of_element_located(form_page.AUTOMATION_TOOLS_SECTION))
        automation_tools_text = form_page.get_automation_tools_text()
        message_field = wait.until(EC.presence_of_element_located(form_page.MESSAGE_FIELD))
        message_field.send_keys(automation_tools_text)

    with allure.step("Шаг 7: Проверяем заполнение полей"):
        assert name_field.get_attribute("value") == "John Doe", "Неправильное имя"
        assert email_field.get_attribute("value") == "john.doe@example.com", "Неправильный email"
        assert water_checkbox.is_selected(), "Чекбокс Water не выбран"
        assert coffee_checkbox.is_selected(), "Чекбокс Coffee не выбран"
        assert blue_radio.is_selected(), "Радиокнопка Blue не выбрана"
        selected_option = automation_select.first_selected_option.text
        assert selected_option == "Yes", "Неправильная опция в выпадающем списке"
        expected_message = "Selenium\nPlaywright\nCypress\nAppium\nKatalon Studio"
        assert message_field.get_attribute("value") == expected_message, "Неправильный текст в поле Message"

    with allure.step("Шаг 8: Нажимаем Submit и обрабатываем алерт"):
        submit_button = wait.until(EC.element_to_be_clickable(form_page.SUBMIT_BUTTON))
        actions = ActionChains(driver)
        actions.move_to_element(submit_button).perform()
        submit_button.click()

        # Обработка алерта
        wait.until(EC.alert_is_present())
        alert = driver.switch_to.alert
        assert alert.text == "Message received!", "Текст алерта не соответствует ожидаемому"
        alert.accept()

    with allure.step("Шаг 9: Тест завершен"):
        print("Тест завершен. Все проверки пройдены.")
