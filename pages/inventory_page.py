
from selenium.webdriver.common.by import By


class InventoryPage:

    def __init__(self, driver):
        self.driver = driver

        # Локатори
        self.page_title = (By.CLASS_NAME, "title")

        self.backpack_button = (
            By.ID, "add-to-cart-sauce-labs-backpack"
        )

        self.cart_icon = (
            By.CLASS_NAME, "shopping_cart_link"
        )

    # Отримання заголовка сторінки
    def get_title_text(self):
        return self.driver.find_element(
            *self.page_title
        ).text

    # Додавання рюкзака до кошика
    def add_backpack_to_cart(self):
        self.driver.find_element(
            *self.backpack_button
        ).click()

    # Перехід до кошика
    def open_cart(self):
        self.driver.find_element(
            *self.cart_icon
        ).click()
