import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.login_signup_page import LoginSignupPage
from pages.account_form_page import AccountFormPage
from pages.account_status_page import AccountStatusPage


def test_tc_reg_002_signup_with_existing_email(driver):
    email = f"qa.tester.{int(time.time())}@example.com"
    password = "Test1234!"

    login_page = LoginSignupPage(driver)
    login_page.open()
    login_page.start_signup("QA Tester", email)

    form = AccountFormPage(driver)
    form.fill_account_details(
        password=password, first_name="QA", last_name="Tester",
        address="Test Street 123", country="Canada", state="Ontario",
        city="Toronto", zipcode="12345", mobile_number="3001234567",
    )
    form.submit()

    status = AccountStatusPage(driver)
    status.click_continue()
    driver.find_element(By.CSS_SELECTOR, "a[href='/logout']").click()

    login_page.open()
    login_page.start_signup("QA Tester", email)
    error = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(text(), 'Email Address already exist!')]")
        )
    )
    assert "email address already exist" in error.text.lower()

    login_page.open()
    login_page.login(email, password)
    status.delete_account()
    assert "account deleted" in status.get_deleted_message().lower()
