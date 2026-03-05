import time
from selenium.webdriver.common.by import By


def test_guest_should_see_add_to_cart_button(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
    browser.get(link)

    # Рекомендуется оставить sleep для визуальной проверки языка проверяющими (согласно п. 2 критериев)
    # time.sleep(30)

    # Ищем кнопку добавления в корзину
    # Используем find_elements, чтобы тест не упал с ошибкой сразу, а мы могли сделать assert
    add_to_cart_button = browser.find_elements(By.CSS_SELECTOR, ".btn-add-to-basket")

    # Проверяем, что список элементов не пуст (кнопка найдена)
    assert len(add_to_cart_button) > 0, "Add to cart button was not found on the page!"