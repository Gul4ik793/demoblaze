from selenium.webdriver.common.by import By


class Product:
    def __init__(self, driver):
        self.driver = driver

    def wrapper(self):
        return self.driver.find_element(By.CLASS_NAME, "col-lg-4.col-md-6.mb-4")

    def get_product_by_title(self, title):
        return self.wrapper().find_element(By.XPATH, f'//div/h4/a[contains(text(),"{title}")]')