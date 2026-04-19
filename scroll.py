from selenium import webdriver
from Basepage import *

class B(A):
    def open(self):
        self.driver.get("https://www.google.com/")

        self.driver.save_screenshot("test.png")


ob=B()
ob.open()
ob.After_scenario()

