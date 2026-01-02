from selenium.webdriver.common.by import By

LOGIN_REGISTER_BUTTON = (By.XPATH,
                         "//button[contains(text(), 'Вход и регистрация')]")
CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Создать аккаунт')]")
LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")
NO_ACCOUNT_BUTTON = (By.XPATH, '//button[contains(text(), "Нет аккаунта")]')
AVATAR_BUTTON = (By.XPATH, "//button[contains(@class, 'circleSmall')]")

EMAIL_INPUT = (By.NAME, "email")
PASSWORD_INPUT = (By.NAME, "password")
CONFIRM_PASSWORD_INPUT = (By.NAME, "submitPassword")

ICON_USER = (By.XPATH, '//button[@class="circleSmall"]')
NAME_USER = (By.XPATH, "//h3[contains(@class, 'profileText name')]")

TITLE = (By.XPATH, "//div[contains(@class,'popUp_titleRow')]//h1")
CLOSE_BUTTON = (By.XPATH, "//button[contains(@class,'popUp_XBtn')]")

LABEL_ERROR = (By.XPATH, "//span[@class='input_span__yWPqB' and text()='Ошибка']")
EMAIL_ERR_FIELD = (By.CSS_SELECTOR, "div.popUp_inputColumn__RgD8n div:nth-child(1) .input_invalid")
PASS_ERR_FIELD = (By.CSS_SELECTOR, "div.popUp_inputColumn__RgD8n div:nth-child(2) .input_invalid")
CONFIRM_ERR_FIELD = (By.CSS_SELECTOR, "div.popUp_inputColumn__RgD8n div:nth-child(3) .input_invalid")
ERROR_MESSAGE = (By.XPATH, "//*[contains(text(), 'Пароли не совпадают')]")

BUTTON_CREATE_AD = (
    By.XPATH,
    "//button[contains(text(), 'Разместить объявление')]"
)
INPUT_TITLE = (By.XPATH, "//input[@placeholder='Название']")
INPUT_DESCRIPTION = (By.XPATH, "//textarea[@placeholder='Описание товара']")
INPUT_PRICE = (By.CSS_SELECTOR, "input[name='price']")
BUTTON_PUBLISH = (By.XPATH, "//button[text()='Опубликовать']")
DROPDOWN_CATEGORY = (By.XPATH, ".//button[contains(@class, 'dropDownMenu_arrowDown')]")
SELECT_CATEGORY = (By.XPATH, '//span[text()="Хобби"]/parent::button[starts-with(@class, "dropDownMenu_btn")]')
DROPDOWN_CITY = (By.XPATH, "//input[@name='city']/following-sibling::button")
SELECT_CITY = (By.XPATH, '//button[.//span[text()="Новосибирск"]]')
RADIO_CONDITION = (By.CSS_SELECTOR,
                   'div.radioUnput_shell__Wtdwe input[value="Б/У"] + div.radioUnput_inputRegular__FbVbr')
SECTION_MY_ADS = (By.XPATH, "//h1[text()='Мои объявления']")
ITEM_AD = (By.XPATH, "//div[contains(@class, 'card')]")
NOTIFICATION_MODAL = (By.XPATH, "//h1[text()='Чтобы разместить объявление, авторизуйтесь']")
NEXT_PAGE_BUTTON = (By.XPATH, "//button[contains(@class, 'arrowButton--right') and not(@disabled)]")
NEXT_PAGE_DISABLED = (By.XPATH, "//button[contains(@class, 'arrowButton--right') and @disabled]")
