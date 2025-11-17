import time
from selenium.webdriver.common.by import By


def test_add_to_cart_button_exists(browser):
    # Открываем страницу товара
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)

    # Даем странице время для загрузки
    time.sleep(2)

    # Ищем кнопку добавления в корзину (новый синтаксис Selenium 4)
    add_to_cart_button = browser.find_elements(By.CSS_SELECTOR, "button.btn-add-to-basket")

    # Проверяем, что кнопка существует на странице
    assert len(add_to_cart_button) > 0, "Add to cart button not found on the page"

    # Дополнительная проверка: кнопка должна быть видимой
    assert add_to_cart_button[0].is_displayed(), "Add to cart button is not visible"

    # Можно также проверить текст кнопки (опционально)
    button_text = add_to_cart_button[0].text
    print(f"Button text: '{button_text}'")