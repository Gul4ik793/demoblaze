from selenium.webdriver.common.by import By


class Pagination:
    def __init__(self, driver):
        self.driver = driver

    def wrapper(self):
        return self.driver.find_element(By.ID, "frm")

    def get_pagination_by_title(self, title):
        return self.wrapper().find_element(By.XPATH, f'//button[contains(text(),"{title}")]')