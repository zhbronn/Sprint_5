from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from web_locators.locators import *
from data.urls import Urls
from data.data import PersonData


class TestStellarBurgersLoginLogoutForm:



    def test_login_sign_in_button_show_main_page(self, driver):
        """Проверка успешного входа через кнопку 'Войти в аккаунт' на главной."""
        # 1. Открываем главную страницу (фикстура driver это делает)
        # 2. Кликаем по кнопке входа
        driver.find_element(*MainPage.mn_auth).click()
        WebDriverWait(driver, 8).until(
            EC.presence_of_element_located(AuthLogin.al_login_text)
        )

        # 3. Вводим учётные данные
        driver.find_element(*AuthLogin.al_email_field).send_keys(PersonData.login)
        driver.find_element(*AuthLogin.al_password_field).send_keys(PersonData.password)

        # 4. Отправляем форму
        driver.find_element(*AuthLogin.al_login_button_any_forms).click()
        WebDriverWait(driver, 5).until(
            EC.presence_of_element_located(MainPage.mn_order_button)
        )

        # 5. Проверяем результат (успешный вход)
        order_button = driver.find_element(*MainPage.mn_order_button)
        assert driver.current_url.rstrip('/') == Urls.url_main_page.rstrip('/') and order_button.text == 'Оформить заказ'

    def test_login_personal_account_button_show_main_page(self, driver):
        """Проверка успешного входа через кнопку 'Личный Кабинет'."""
        driver.find_element(*MainPage.mn_profile_button).click()
        WebDriverWait(driver, 8).until(
            EC.presence_of_element_located(AuthLogin.al_login_text)
        )

        driver.find_element(*AuthLogin.al_email_field).send_keys(PersonData.login)
        driver.find_element(*AuthLogin.al_password_field).send_keys(PersonData.password)

        driver.find_element(*AuthLogin.al_login_button_any_forms).click()
        WebDriverWait(driver, 8).until(
            EC.presence_of_element_located(MainPage.mn_order_button)
        )

        order_button = driver.find_element(*MainPage.mn_order_button)
        assert driver.current_url.rstrip('/') == Urls.url_main_page.rstrip('/') and order_button.text == 'Оформить заказ'

    def test_login_registration_form_sign_in_button(self, driver):
        """Проверка успешного входа через кнопку 'Войти' в форме регистрации."""
        driver.get(Urls.url_register)

        driver.find_element(*AuthLogin.al_login_text_with_href).click()
        WebDriverWait(driver, 8).until(
            EC.presence_of_element_located(AuthLogin.al_login_text)
        )

        driver.find_element(*AuthLogin.al_email_field).send_keys(PersonData.login)
        driver.find_element(*AuthLogin.al_password_field).send_keys(PersonData.password)

        driver.find_element(*AuthLogin.al_login_button_any_forms).click()
        WebDriverWait(driver, 8).until(
            EC.presence_of_element_located(MainPage.mn_order_button)
        )

        order_button = driver.find_element(*MainPage.mn_order_button)
        assert driver.current_url.rstrip('/') == Urls.url_main_page.rstrip('/') and order_button.text == 'Оформить заказ'

    def test_login_forgot_password_form_sign_in_button(self, driver):
        """Проверка успешного входа через кнопку 'Войти' в форме 'Восстановление пароля'."""
        driver.get(Urls.url_forgot_password)

        driver.find_element(*AuthPassword.ap_login_text_with_href).click()
        WebDriverWait(driver, 8).until(
            EC.presence_of_element_located(AuthLogin.al_login_text)
        )

        driver.find_element(*AuthLogin.al_email_field).send_keys(PersonData.login)
        driver.find_element(*AuthLogin.al_password_field).send_keys(PersonData.password)

        driver.find_element(*AuthLogin.al_login_button_any_forms).click()
        WebDriverWait(driver, 8).until(
            EC.presence_of_element_located(MainPage.mn_order_button)
        )

        order_button = driver.find_element(*MainPage.mn_order_button)
        assert driver.current_url.rstrip('/') == Urls.url_main_page.rstrip('/') and order_button.text == 'Оформить заказ'