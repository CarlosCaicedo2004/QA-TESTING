from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://automationexercise.com/login"


class LoginSignupPage:
    LOGIN_EMAIL = (By.CSS_SELECTOR, "[data-qa='login-email']")
    LOGIN_PASSWORD = (By.CSS_SELECTOR, "[data-qa='login-password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "[data-qa='login-button']")
    SIGNUP_NAME = (By.CSS_SELECTOR, "[data-qa='signup-name']")
    SIGNUP_EMAIL = (By.CSS_SELECTOR, "[data-qa='signup-email']")
    SIGNUP_BUTTON = (By.CSS_SELECTOR, "[data-qa='signup-button']")
    LOGIN_ERROR = (By.XPATH, "//*[contains(text(), 'Your email or password is incorrect!')]")
    SIGNUP_ERROR = (By.XPATH, "//*[contains(text(), 'Email Address already exist!')]")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(URL)

    def start_signup(self, name, email):
        self.driver.find_element(*self.SIGNUP_NAME).send_keys(name)
        self.driver.find_element(*self.SIGNUP_EMAIL).send_keys(email)
        self.driver.find_element(*self.SIGNUP_BUTTON).click()

    def login(self, email, password):
        self.driver.find_element(*self.LOGIN_EMAIL).send_keys(email)
        self.driver.find_element(*self.LOGIN_PASSWORD).send_keys(password)
        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def get_login_error(self):
        element = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.LOGIN_ERROR)
        )
        return element.text

    def get_signup_error(self):
        element = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.SIGNUP_ERROR)
        )
        return element.text
