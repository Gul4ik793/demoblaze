from selenium.webdriver.common.by import By


class LeftMenu:
    def __init__(self, driver):
        self.driver = driver

    def wrapper(self):
        return self.driver.find_element(By.ID, "itemc")

    def get_left_menu_by_title(self, title):
        return self.wrapper().find_element(By.XPATH, f'//a[contains(text(), "{title}")]')



