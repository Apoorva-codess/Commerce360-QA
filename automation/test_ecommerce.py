from selenium.common.exceptions import StaleElementReferenceException
import pytest
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


BASE_URL = "https://www.saucedemo.com/"

SCREENSHOTS = Path(__file__).resolve().parents[1] / "screenshots" / "automation"
SCREENSHOTS.mkdir(parents=True, exist_ok=True)


@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(BASE_URL)

    yield driver

    driver.quit()


def login(driver, username, password):
    driver.find_element(By.ID, "user-name").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "login-button").click()


def test_valid_login(browser):
    login(browser, "standard_user", "secret_sauce")

    WebDriverWait(browser, 10).until(
        EC.url_contains("inventory.html")
    )

    assert "inventory.html" in browser.current_url

    browser.save_screenshot(
        str(SCREENSHOTS / "AUTO001_valid_login.png")
    )


def test_invalid_login(browser):
    login(browser, "standard_user", "wrong_password")

    error = WebDriverWait(browser, 10).until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "[data-test='error']")
        )
    )

    assert "Username and password do not match" in error.text

    browser.save_screenshot(
        str(SCREENSHOTS / "AUTO002_invalid_login.png")
    )


def test_add_product_to_cart(browser):
    login(browser, "standard_user", "secret_sauce")

    wait = WebDriverWait(
        browser, 10,
        ignored_exceptions=(StaleElementReferenceException,)
    )

    wait.until(EC.url_contains("inventory.html"))

    def click_add_to_cart(driver):
        driver.find_element(
            By.ID, "add-to-cart-sauce-labs-backpack"
        ).click()
        return True

    wait.until(click_add_to_cart)

    wait.until(
        EC.text_to_be_present_in_element(
            (By.CLASS_NAME, "shopping_cart_badge"), "1"
        )
    )

    def open_cart(driver):
        driver.find_element(
            By.CLASS_NAME, "shopping_cart_link"
        ).click()
        return True

    wait.until(open_cart)

    wait.until(EC.url_contains("cart.html"))

    product_name = wait.until(
        lambda driver: driver.find_element(
            By.CLASS_NAME, "inventory_item_name"
        ).text
    )

    assert product_name == "Sauce Labs Backpack"

    browser.save_screenshot(
        str(SCREENSHOTS / "AUTO003_add_to_cart.png")
    )