from selenium.webdriver.common.by import By


class Catalog:
    def __init__(self, driver):
        self.driver = driver

    def wrapper(self):
        return self.driver.find_element(By.ID, "tbodyid")

    def get_product_by_title(self, title):
        return self.wrapper().find_element(By.XPATH, f'//a[contains(text(), "{title}")]')