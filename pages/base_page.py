from selenium import webdriver
from selenium.webdriver.common.by import By
import time 
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self,driver):
        self.driver=driver
        self.wait=WebDriverWait
        
