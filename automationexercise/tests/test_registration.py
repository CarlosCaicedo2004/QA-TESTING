import time

from pages.login_signup_page import LoginSignupPage
from pages.account_form_page import AccountFormPage
from pages.account_status_page import AccountStatusPage

PASSWORD = "Test1234!"


def new_email():
    return f"qa.tester.{int(time.time())}@example.com"


def register_user(driver, email):
    login_page = LoginSignupPage(driver)
    login_page.open()
    login_page.start_signup("QA Tester", email)

    form = AccountFormPage(driver)
    form.fill_account_details(
        password=PASSWORD,
        first_name="QA",
        last_name="Tester",
        address="Test Street 123",
        country="Canada",
        state="Ontario",
        city="Toronto",
        zipcode="12345",
        mobile_number="3001234567",
    )
    form.submit()


def test_start_signup_opens_account_form(driver):
    page = LoginSignupPage(driver)
    page.open()
    page.start_signup("QA Tester", new_email())
    assert "/signup" in driver.current_url


def test_tc_reg_001_register_and_delete_account(driver):
    register_user(driver, new_email())

    status = AccountStatusPage(driver)
    assert "account created" in status.get_created_message().lower()

    status.click_continue()
    status.delete_account()
    assert "account deleted" in status.get_deleted_message().lower()


def test_tc_login_001_invalid_credentials_show_error(driver):
    page = LoginSignupPage(driver)
    page.open()
    page.login("no.existe.123@example.com", "clave_falsa")
    assert "your email or password is incorrect" in page.get_login_error().lower()


def test_tc_reg_002_signup_with_existing_email(driver):
    email = new_email()
    register_user(driver, email)

    status = AccountStatusPage(driver)
    status.click_continue()
    status.logout()

    login_page = LoginSignupPage(driver)
    login_page.open()
    login_page.start_signup("QA Tester", email)
    assert "email address already exist" in login_page.get_signup_error().lower()

    # Cleanup: log in with that account and delete it
    login_page.open()
    login_page.login(email, PASSWORD)
    status.delete_account()
    assert "account deleted" in status.get_deleted_message().lower()
