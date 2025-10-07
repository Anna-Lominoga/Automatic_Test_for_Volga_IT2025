# Автоматизация UI-тестов для Practice Automation Website

Этот проект содержит автоматизированные тесты, написанные на Python с использованием Selenium и Pytest, для проверки 
функциональности трех страниц сайта:

*   [https://practice-automation.com/form-fields/](https://practice-automation.com/form-fields/) - Тесты Формы
*   [https://practice-automation.com/click-events/](https://practice-automation.com/click-events/) - Тесты Клика
*   [https://practice-automation.com/popups/](https://practice-automation.com/popups/) - Тесты Модальных Окон


## Используемые технологии
*   **Язык:** Python 3.13
*   **Автоматизация:** Selenium WebDriver 4.x
*   **Тестовый фреймворк:** Pytest
*   **Управление драйверами:** WebDriver-Manager
*   **Отчетность:** Allure Reports (для генерации отчетов со скриншотами)
*   **Структура:** Page Object Model (POM)

---

## Структура проекта

| Папка/Файл | Назначение |
| :--- | :--- |
| `pages/` | Содержит Page Objects (шаблоны страниц). |
| `tests/` | Содержит тестовые сценарии (Pytest). |
| `conftest.py` | Файл конфигурации Pytest, содержит фикстуру для драйвера и хук для Allure (скриншоты при падении). |
| `.gitignore` | Файл, указывающий Git, какие файлы и папки игнорировать (логи, кэш, IDE-файлы). |
| `requirements.txt` | Список всех библиотек, необходимых для запуска проекта. |
| `allure-results/` | Папка для сырых результатов тестов Allure (игнорируется Git'ом). |
| `allure-report/` | Папка для сгенерированного HTML-отчета (игнорируется Git'ом). |

---

## Тестовые Сценарии (Описание)

Все тесты написаны с учетом того, что они выполняются в **Headless режиме** и генерируют отчеты **Allure**.

### 1. Тесты Формы (`test_form_page.py`)
*   **Сценарий `test_fill_form`:** Проверка заполнения и валидации всех доступных полей формы.
*   **Шаги:**
    1.  Открыть страницу формы.
    2.  Заполнить поля Name и Email.
    3.  Выбрать чекбоксы (Water, Coffee).
    4.  Выбрать радиокнопку (Blue).
    5.  Выбрать опцию "Yes" в выпадающем списке.
    6.  Извлечь список "Automation tools" и вставить его в поле "Message".
    7.  Проверить, что все поля заполнены корректно (до отправки).
    8.  Нажать Submit.
    9.  Обработать JavaScript-алерт "Message received!".

### 2. Тесты Клика (`test_click_events_page.py`)
*   **Сценарий `test_animal_sounds`:** Проверка, что клик по кнопке вызывает соответствующий текст.
*   **Шаги:** Последовательно кликнуть на кнопки Cat, Dog, Pig, Cow и проверить, что в области вывода появляется 
* ожидаемый текст ("Meow!", "Woof!", "Oink!", "Moo!").

### 3. Тесты Модальных Окон (`test_modal_page.py`)
*   **Сценарий:** Проверка всех трех типов всплывающих JavaScript-окон (Alert, Confirm, Prompt).
*   **Шаги:**
    *   **Alert:** Кликнуть, проверить текст ("Hi there, pal!"), принять алерт.
    *   **Confirm (OK):** Кликнуть, принять алерт, проверить результат на странице ("OK it is!").
    *   **Confirm (Cancel):** Кликнуть, отклонить алерт, проверить результат на странице ("Cancel it is!").
    *   **Prompt (Input + OK):** Кликнуть, ввести текст ("Alice"), принять алерт, проверить результат на странице 
    * ("Nice to meet you, Alice!").
    *   **Prompt (Cancel):** Кликнуть, отклонить алерт, проверить результат на странице ("Fine, be that way...").

---

## Инструкции по запуску

1.  **Установка зависимостей:**
    ```bash
    pip install -r requirements.txt
    ```
2.  **Установка Allure Commandline** (если не сделано): Установить Allure, добавить `C:\Users\Аня\allure-2.35.1\allure-2.35.1\bin` в системную переменную PATH и перезапустить PyCharm.
3.  **Финальный прогон тестов (в Headless режиме):**
    ```bash
    pytest --alluredir=./allure-results
    ```
4.  **Генерация отчета:**
    ```bash
    allure generate ./allure-results --clean -o ./allure-report
    allure open ./allure-report
    ```


