from behave import given, when, then
from selenium.webdriver.common.by import By


@given('I open the Swag Labs login page')
def open_login_page(context):

    context.driver.get("https://www.saucedemo.com/")


@when('I enter username "{user}" and password "{pwd}"')
def enter_credentials(context, user, pwd):

    # Знаходимо поле логіна
    username_field = context.driver.find_element(
        By.ID, "user-name"
    )

    username_field.send_keys(user)

    # Знаходимо поле пароля
    password_field = context.driver.find_element(
        By.ID, "password"
    )

    password_field.send_keys(pwd)


@when('I click the login button')
def click_login(context):

    login_button = context.driver.find_element(
        By.ID, "login-button"
    )

    login_button.click()


@then('I should be redirected to the inventory page')
def verify_redirect(context):

    # Перевіряємо адресу сторінки
    assert "inventory.html" in context.driver.current_url

    # Перевіряємо заголовок сторінки
    title = context.driver.find_element(
        By.CLASS_NAME, "title"
    ).text

    assert title == "Products"
