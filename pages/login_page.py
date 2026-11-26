
from selenium.webdriver.common.by import By


class LoginPage:

    def __init__(self, driver):
        self.driver = driver

        self.url = "https://www.saucedemo.com/"

        # Локатори елементів сторінки
        self.username_input = (By.ID, "user-name")
        self.password_input = (By.ID, "password")
        self.login_button = (By.ID, "login-button")

    # Відкриття сторінки
    def open(self):
        self.driver.get(self.url)

    # Введення логіна
    def enter_username(self, username):
        self.driver.find_element(
            *self.username_input
        ).send_keys(username)

    # Введення пароля
    def enter_password(self, password):
        self.driver.find_element(
            *self.password_input
        ).send_keys(password)

    # Натискання кнопки входу
    def click_login(self):
        self.driver.find_element(
            *self.login_button
        ).click()

    # Повний процес авторизації
    def do_login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()
