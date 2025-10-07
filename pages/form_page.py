from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import Select

class FormPage:
    """
    Page Object для страницы с формой (https://practice-automation.com/form-fields/)
    """

    def __init__(self, driver: WebDriver):
        """
        Конструктор класса - принимает экземпляр WebDriver.
        """
        self.driver = driver

    # Локаторы элементов страницы
    NAME_FIELD = (By.ID, "name-input")
    EMAIL_FIELD = (By.ID, "email")

    WATER_CHECKBOX = (By.ID, "drink1")
    MILK_CHECKBOX = (By.ID, "drink2")
    COFFEE_CHECKBOX = (By.ID, "drink3")
    WINE_CHECKBOX = (By.ID, "drink4")
    CTRL_ALT_DELIGHT_CHECKBOX = (By.ID, "drink5")

    RED_RADIO = (By.ID, "color1")
    BLUE_RADIO = (By.ID, "color2")
    YELLOW_RADIO = (By.ID, "color3")
    GREEN_RADIO = (By.ID, "color4")
    FFC0CB_RADIO = (By.ID, "color5")

    AUTOMATION_SELECT = (By.ID, "automation")

    AUTOMATION_TOOLS_SECTION = (By.XPATH, "//label[text()='Automation tools']/following-sibling::ul")

    MESSAGE_FIELD = (By.ID, "message")
    SUBMIT_BUTTON = (By.ID, "submit-btn")

    def open(self):
        """
        Открывает страницу с формой.
        """
        self.driver.get("https://practice-automation.com/form-fields/")

    def enter_name(self, name):
        """
        Вводит имя в поле "Name".
        """
        name_field = self.driver.find_element(*self.NAME_FIELD)
        name_field.send_keys(name)

    def enter_email(self, email):
        """
        Вводит email в поле "Email".
        """
        email_field = self.driver.find_element(*self.EMAIL_FIELD)
        email_field.send_keys(email)

    def select_water(self):
        """
        Выбирает чекбокс "Water" (используем JavaScript для клика).
        """
        water_checkbox = self.driver.find_element(*self.WATER_CHECKBOX)
        self.driver.execute_script("arguments[0].click();", water_checkbox)

    def select_milk(self):
        """
        Выбирает чекбокс "Milk" (используем JavaScript для клика).
        """
        milk_checkbox = self.driver.find_element(*self.MILK_CHECKBOX)
        self.driver.execute_script("arguments[0].click();", milk_checkbox)

    def select_coffee(self):
        """
        Выбирает чекбокс "Coffee" (используем JavaScript для клика).
        """
        coffee_checkbox = self.driver.find_element(*self.COFFEE_CHECKBOX)
        self.driver.execute_script("arguments[0].click();", coffee_checkbox)

    def select_wine(self):
        """
        Выбирает чекбокс "Wine" (используем JavaScript для клика).
        """
        wine_checkbox = self.driver.find_element(*self.WINE_CHECKBOX)
        self.driver.execute_script("arguments[0].click();", wine_checkbox)

    def select_ctrl_alt_delight(self):
        """
        Выбирает чекбокс "Ctrl-Alt-Delight" (используем JavaScript для клика).
        """
        ctrl_alt_delight_checkbox = self.driver.find_element(*self.CTRL_ALT_DELIGHT_CHECKBOX)
        self.driver.execute_script("arguments[0].click();", ctrl_alt_delight_checkbox)

    def select_red(self):
        """
        Выбирает радиокнопку "Red".
        """
        red_radio = self.driver.find_element(*self.RED_RADIO)
        self.driver.execute_script("arguments[0].click();", red_radio)

    def select_blue(self):
        """
        Выбирает радиокнопку "Blue".
        """
        blue_radio = self.driver.find_element(*self.BLUE_RADIO)
        self.driver.execute_script("arguments[0].click();", blue_radio)

    def select_yellow(self):
        """
        Выбирает радиокнопку "Yellow".
        """
        yellow_radio = self.driver.find_element(*self.YELLOW_RADIO)
        self.driver.execute_script("arguments[0].click();", yellow_radio)

    def select_green(self):
        """
        Выбирает радиокнопку "Green".
        """
        green_radio = self.driver.find_element(*self.GREEN_RADIO)
        self.driver.execute_script("arguments[0].click();", green_radio)

    def select_ffc0cb(self):
        """
        Выбирает радиокнопку "#FFC0CB".
        """
        ffc0cb_radio = self.driver.find_element(*self.FFC0CB_RADIO)
        self.driver.execute_script("arguments[0].click();", ffc0cb_radio)

    def select_automation_option(self, option_text):
        """
        Выбирает опцию в выпадающем списке "Do you like automation?".
        """
        automation_select_element = self.driver.find_element(*self.AUTOMATION_SELECT)
        automation_select = Select(automation_select_element)
        automation_select.select_by_visible_text(option_text)

    def get_automation_tools_text(self):
        """
        Возвращает текст из раздела "Automation tools".
        """
        automation_tools_section = self.driver.find_element(*self.AUTOMATION_TOOLS_SECTION)
        return automation_tools_section.text

    def enter_message(self, message):
        """
        Вводит сообщение в поле "Message".
        """
        message_field = self.driver.find_element(*self.MESSAGE_FIELD)
        message_field.send_keys(message)

    def click_submit(self):
        """
        Нажимает кнопку "Submit" (используем JavaScript для клика).
        """
        submit_button = self.driver.find_element(*self.SUBMIT_BUTTON)
        self.driver.execute_script("arguments[0].click();", submit_button)
