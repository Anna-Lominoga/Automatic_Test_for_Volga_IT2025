from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time # Временный импорт для time.sleep, можно будет удалить

class ModalPage:
    """
    Page Object для страницы "Popups" (https://practice-automation.com/popups/)
    """

    def __init__(self, driver: WebDriver):
        """
        Конструктор класса. Принимает экземпляр WebDriver.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10) # Максимальное время ожидания 10 секунд

    # СКОРРЕКТИРОВАННЫЕ Локаторы кнопок (по ID)
    ALERT_POPUP_BUTTON = (By.ID, "alert")
    CONFIRM_POPUP_BUTTON = (By.ID, "confirm")
    PROMPT_POPUP_BUTTON = (By.ID, "prompt")

    # СКОРРЕКТИРОВАННЫЕ Локаторы для элементов, которые отображают текст после взаимодействия
    CONFIRM_RESULT_AREA = (By.ID, "confirmResult")
    PROMPT_RESULT_AREA = (By.ID, "promptResult")

    def open(self):
        """
        Открывает страницу Popups.
        """
        self.driver.get("https://practice-automation.com/popups/")
        # Ожидаем появления кнопки "Alert Popup" как индикатора загрузки страницы
        self.wait.until(EC.presence_of_element_located(self.ALERT_POPUP_BUTTON))
        time.sleep(0.5) # Небольшая задержка после загрузки, на всякий случай

    def click_alert_popup(self):
        """
        Нажимает кнопку "Alert Popup".
        """
        button = self.wait.until(EC.element_to_be_clickable(self.ALERT_POPUP_BUTTON))
        self.driver.execute_script("arguments[0].click();", button) # Используем JS-клик

    def click_confirm_popup(self):
        """
        Нажимает кнопку "Confirm Popup".
        """
        button = self.wait.until(EC.element_to_be_clickable(self.CONFIRM_POPUP_BUTTON))
        self.driver.execute_script("arguments[0].click();", button) # Используем JS-клик

    def click_prompt_popup(self):
        """
        Нажимает кнопку "Prompt Popup".
        """
        button = self.wait.until(EC.element_to_be_clickable(self.PROMPT_POPUP_BUTTON))
        self.driver.execute_script("arguments[0].click();", button) # Используем JS-клик

    def get_alert_text(self):
        """
        Возвращает текст текущего алерта и ожидает его появления.
        """
        alert = self.wait.until(EC.alert_is_present())
        return alert.text

    def accept_alert(self):
        """
        Принимает (нажимает "ОК") текущий алерт.
        """
        alert = self.wait.until(EC.alert_is_present())
        alert.accept()

    def dismiss_alert(self):
        """
        Отклоняет (нажимает "Отмена") текущий алерт.
        """
        alert = self.wait.until(EC.alert_is_present())
        alert.dismiss()

    def send_keys_to_prompt(self, text):
        """
        Вводит текст в поле Prompt-алерта, затем принимает его.
        """
        alert = self.wait.until(EC.alert_is_present())
        alert.send_keys(text)
        alert.accept() # После ввода текста, обычно нажимаем OK

    def get_confirm_result_text(self):
        """
        Возвращает текст из области результатов Confirm Popup на странице.
        """
        # Ожидаем, что элемент с результатом станет видимым и содержать текст
        return self.wait.until(EC.visibility_of_element_located(self.CONFIRM_RESULT_AREA)).text

    def get_prompt_result_text(self):
        """
        Возвращает текст из области результатов Prompt Popup на странице.
        """
        # Ожидаем, что элемент с результатом станет видимым и содержать текст
        return self.wait.until(EC.visibility_of_element_located(self.PROMPT_RESULT_AREA)).text

