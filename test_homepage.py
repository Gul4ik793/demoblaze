import pytest
from conftest import driver
from Pages.homepage import HomePage
import time


def test_homepage(driver):
    homepage = HomePage(driver)
    homepage.open()
    time.sleep(2)

    homepage.click_in_left_menu_by_title("Phones")

    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(2)

    homepage.click_in_pagination_by_title("Next")
    time.sleep(2)

    homepage.click_in_product_by_title("MacBook Pro")
    time.sleep(2)

    assert "MacBook Pro" in homepage.get_header_text(), "Ошибка"


