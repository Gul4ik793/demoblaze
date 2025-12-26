from selenium.webdriver.common.by import By
from Components.leftmenu import LeftMenu
from Controls.pagination import Pagination
from Controls.product import Product



class HomePage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "https://www.demoblaze.com/index.html"


    def open(self):
        self.driver.get(self.url)

    def get_left_menu(self):
        return LeftMenu(self.driver)

    def click_in_left_menu_by_title(self, title):
        self.get_left_menu().get_left_menu_by_title(title).click()

    def get_pagination(self):
        return Pagination(self.driver)

    def click_in_pagination_by_title(self, title):
        self.get_pagination().get_pagination_by_title(title).click()

    def get_product(self):
        return Product(self.driver)

    def click_in_product_by_title(self, title):
        self.get_product().get_product_by_title(title).click()

    def wrapper(self):
        return self.driver.find_element(By.XPATH, "//h2")

    def get_header_text(self):
        return self.wrapper().text.strip()