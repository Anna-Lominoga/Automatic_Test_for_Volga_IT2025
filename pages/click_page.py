from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ClickPage:
    """
    Page Object для страницы "Click Events" (https://practice-automation.com/click-events/)
    """

    def __init__(self, driver: WebDriver):
        """
        Конструктор класса. Принимает экземпляр WebDriver.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10) # Создаем объект ожидания

    # Локаторы элементов страницы
    CAT_BUTTON = (By.XPATH, "//button[b='Cat']")
    DOG_BUTTON = (By.XPATH, "//button[b='Dog']")
    PIG_BUTTON = (By.XPATH, "//button[b='Pig']")
    COW_BUTTON = (By.XPATH, "//button[b='Cow']")
    DISPLAY_TEXT_AREA = (By.ID, "demo")

    def open(self):
        """
        Открывает страницу "Click Events".
        """
        self.driver.get("https://practice-automation.com/click-events/")
        # Ожидаем появления кнопки "Cat" как индикатора загрузки страницы
        self.wait.until(EC.presence_of_element_located(self.CAT_BUTTON))

    def click_cat_button(self):
        """
        Нажимает кнопку "Cat".
        """
        cat_button = self.wait.until(EC.element_to_be_clickable(self.CAT_BUTTON))
        self.driver.execute_script("arguments[0].click();", cat_button) # Используем JS-клик

    def click_dog_button(self):
        """
        Нажимает кнопку "Dog".
        """
        dog_button = self.wait.until(EC.element_to_be_clickable(self.DOG_BUTTON))
        self.driver.execute_script("arguments[0].click();", dog_button) # Используем JS-клик

    def click_pig_button(self):
        """
        Нажимает кнопку "Pig".
        """
        pig_button = self.wait.until(EC.element_to_be_clickable(self.PIG_BUTTON))
        self.driver.execute_script("arguments[0].click();", pig_button) # Используем JS-клик

    def click_cow_button(self):
        """
        Нажимает кнопку "Cow".
        """
        cow_button = self.wait.until(EC.element_to_be_clickable(self.COW_BUTTON))
        self.driver.execute_script("arguments[0].click();", cow_button) # Используем JS-клик

    def get_display_text(self):
        """
        Возвращает текст, отображаемый в области вывода.
        """
        # Ожидаем, что текст изменится или появится, прежде чем его считывать
        return self.wait.until(EC.presence_of_element_located(self.DISPLAY_TEXT_AREA)).text
