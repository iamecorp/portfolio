import pytest
import os
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.epic("Profile Page")
@allure.feature("Profile Editing")
class TestProfilePage:
    
    BASE_URL = os.getenv("TEST_APP_URL", "http://localhost:8080")
    USERNAME = "test_user"
    PASSWORD = "test_password"
    
    @allure.story("Изменение даты рождения")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("Изменение Birthdate в Profile Page")
    def test_change_birthdate(self, driver):
        new_date = "1990-01-15"
        
        with allure.step("Открыть главную страницу"):
            driver.get(f"{self.BASE_URL}/index.html")
        
        with allure.step("Выполнить логин"):
            username_field = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "username"))
            )
            username_field.send_keys(self.USERNAME)
            
            password_field = driver.find_element(By.ID, "password")
            password_field.send_keys(self.PASSWORD)
            
            login_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Войти')]")
            login_button.click()
        
        with allure.step("Перейти на Profile Page"):
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//h1[contains(text(), 'Профиль пользователя')]"))
            )
        
        with allure.step("Открыть модальное окно Editing"):
            edit_button = WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Редактировать')]"))
            )
            edit_button.click()
            
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "editModal"))
            )
        
        with allure.step("Изменить значение Birthdate"):
            birthdate_field = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "editBirthdate"))
            )
            
            birthdate_field.clear()
            birthdate_field.send_keys(new_date)
            
            driver.execute_script(
                "arguments[0].dispatchEvent(new Event('change', { bubbles: true }));",
                birthdate_field
            )
        
        with allure.step("Нажать кнопку Save"):
            save_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Save')]")
            save_button.click()
            
            WebDriverWait(driver, 10).until(
                EC.invisibility_of_element_located((By.ID, "editModal"))
            )
        
        with allure.step("Проверить, что изменения применились"):
            date_of_birth_field = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, "displayBirthdate"))
            )
            
            actual_date = date_of_birth_field.text
            assert new_date == actual_date, f"Ожидалась дата {new_date}, получено {actual_date}"

