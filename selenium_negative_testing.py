#  Импортируем необходимые библиотеки и модули
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By


#  Chrome. Создаём переменную для опций браузера
options = webdriver.ChromeOptions()
#  Пишем в опции: detach, True -- чтобы Chrome не закрывал окно браузера после завершения работы кода
options.add_experimental_option("detach",True)

#  Включаем Headless-режим -- без открытия браузера
options.add_argument("--headless")

#  Создаём вебдрайвер Chrome, с автоматической проверкой/установкой драйвера и c настройками, которые в options
driver = webdriver.Chrome(
    service=ChromeService(ChromeDriverManager().install()),
    options=options
)
#  Открываем вебдрайвером ссылку
driver.get('https://saucedemo.com/')
# #  Устанавливаем размер окна
# driver.set_window_size(1920,1080)

#  Находим элемент для логина, используя XPATH, и Вводим в поле логин "standard_user"
driver.find_element(By.XPATH, "/html/body/div/div/div[2]/div[1]/div/div/form/div[1]/input").send_keys("standard_user")
print('Login input')

#  Находим элемент для пароля, используя XPATH, и Вводим в поле пароль "secret_sauce_"
driver.find_element(By.XPATH, "/html/body/div/div/div[2]/div[1]/div/div/form/div[2]/input").send_keys("secret_sauce_")
print('Incorrect password input')

#  Найдём и нажмём кнопку входа
driver.find_element(By.ID, "login-button").click()
print('Login button click')

#  Выведем текущий URL и сравним его с URL страницы каталога
get_url = driver.current_url
print(get_url)
time.sleep(10)
inventory_url = 'https://www.saucedemo.com/inventory.html'
assert inventory_url != get_url, "Фактический URL НЕ должен совпадать со страницей каталога."
print("The current URL is correct.")

#  Найдём текст ошибки и сравним его с ожидаемым
warning_text = driver.find_element(By.XPATH, "//h3[@data-test='error']").text
print(f'"{warning_text}" is the found warning text.')
assert warning_text == "Epic sadface: Username and password do not match any user in this service", "Фактический текст ошибки должен совпадать с ожидаемым."
print("The current warning text is correct.")

#  Найдём кнопку закрытия окна (с сообщением об ошибке) и кликнем по ней
driver.find_element(By.XPATH, "//button[@class='error-button']").click()
print("Error button click")

# #  Пауза для визуальной проверки
# time.sleep(10)
#  Закрываем браузер
driver.close()