from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

try:
    driver.get("http://127.0.0.1:5000/login")
    time.sleep(2)

    driver.find_element(By.ID, "usuario").send_keys("admin")
    driver.find_element(By.ID, "password").send_keys("1234")
    driver.find_element(By.ID, "btn_login").click()
    
    time.sleep(2)

    driver.find_element(By.ID, "nombre").send_keys("Filtro de Aceite")
    driver.find_element(By.ID, "codigo").send_keys("FA-001")
    driver.find_element(By.ID, "precio").send_keys("15.50")
    driver.find_element(By.ID, "cantidad").send_keys("20")
    
    driver.find_element(By.ID, "btn_guardar").click()
    
    time.sleep(3)
    
finally:
    driver.quit()