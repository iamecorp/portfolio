import pytest
import os
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.epic("Base Selenium Tests")
@allure.feature("Basic Web Tests")
class TestBaseSelenium:
    
    BASE_URL = os.getenv("TEST_APP_URL", "http://localhost:8080")
    
    @allure.story("Открытие страницы")
    @allure.severity(allure.severity_level.MINOR)
    @allure.title("Проверка открытия главной страницы")
    def test_open_main_page(self, driver):
        with allure.step("Открыть главную страницу"):
            driver.get(f"{self.BASE_URL}/index.html")
        
        with allure.step("Проверить заголовок страницы"):
            assert driver.title is not None
            assert len(driver.title) > 0
            assert "Login" in driver.title or "Вход" in driver.title
    
    @allure.story("Навигация")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Проверка наличия формы логина")
    def test_login_form_present(self, driver):
        with allure.step("Открыть главную страницу"):
            driver.get(f"{self.BASE_URL}/index.html")
        
        with allure.step("Проверить наличие формы логина"):
            username_field = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            password_field = driver.find_element(By.ID, "password")
            login_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Войти')]")
            
            assert username_field is not None
            assert password_field is not None
            assert login_button is not None

