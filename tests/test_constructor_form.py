from web_locators.locators import *


class TestStellarBurgersConstructorForm:

    def test_constructor_go_to_sauces_scroll_to_sauces(self, login):
        """Проверка перехода на "Соусы" """
        driver = login

        driver.find_element(*MainPage.mn_constructor_button).click()
        driver.find_element(*MainPage.mn_sauces_button).click()

        # Получаем элемент кнопки "Соусы" и проверяем наличие активного класса
        sauce_button = driver.find_element(*MainPage.mn_sauces_button)
        assert "tab_tab_type_current__" in sauce_button.get_attribute("class"), \
            "Кнопка 'Соусы' не стала активной после клика"
        
        # Опционально: можно также проверить, что контент прокрутился до соусов
        # Это делается через проверку видимости или скролла к элементу
        # Пример проверки, что заголовок "Соусы" виден в области просмотра
        h_sauce = driver.find_element(*MainPage.mn_h_sauces)
        assert h_sauce.is_displayed(), "Заголовок раздела 'Соусы' не отображается"

    def test_constructor_go_to_filling_scroll_to_filling(self, login):
        """Проверка перехода на "Начинки" """
        driver = login

        driver.find_element(*MainPage.mn_constructor_button).click()
        driver.find_element(*MainPage.mn_filling_button).click()
        
        # Получаем элемент кнопки "Начинки" и проверяем наличие активного класса
        filling_button = driver.find_element(*MainPage.mn_filling_button)
        assert "tab_tab_type_current__" in filling_button.get_attribute("class"), \
            "Кнопка 'Начинки' не стала активной после клика"
        
        # Опционально: проверка отображения заголовка
        h_filling = driver.find_element(*MainPage.mn_h_filling)
        assert h_filling.is_displayed(), "Заголовок раздела 'Начинки' не отображается"

    def test_constructor_go_to_bun_scroll_to_bun(self, login):
        """Проверка перехода на "Булки" """
        driver = login

        driver.find_element(*MainPage.mn_constructor_button).click()
        driver.find_element(*MainPage.mn_filling_button).click()
        driver.find_element(*MainPage.mn_ban_button).click()

        # Получаем элемент кнопки "Булки" и проверяем наличие активного класса
        bun_button = driver.find_element(*MainPage.mn_ban_button)
        assert "tab_tab_type_current__" in bun_button.get_attribute("class"), \
            "Кнопка 'Булки' не стала активной после клика"
        
        # Опционально: проверка отображения заголовка
        h_ban = driver.find_element(*MainPage.mn_h_ban)
        assert h_ban.is_displayed(), "Заголовок раздела 'Булки' не отображается"