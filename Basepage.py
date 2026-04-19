from selenium import webdriver


class A:
    def __init__(self):
        self.driver = webdriver.Chrome()

        self.driver.maximize_window()

    def After_scenario(self):
        self.driver.quit()
        print("its passed")

