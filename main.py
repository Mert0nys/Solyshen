from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Инициализация браузера
driver = webdriver.Chrome()

def login_hh():
    # 1. Открытие hh.ru
    driver.get("https://hh.ru/")

    cookie_policy_close_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, '//button[@data-qa="cookies-policy-informer-accept"]')))
    cookie_policy_close_button.click()

    
    # 2. Клик на кнопку "Войти"
    login_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, '//*[contains(text(), "Войти")]'))
    )
    login_button.click()
    

    login_button = WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, '//*[contains(text(), "Войти")]'))
    )
    login_button.click()

    # 3. Ввод номера телефона
    phone_number = input("Введите ваш номер телефона: ")
    enter_phone_number(phone_number)

    # 4. Подтверждение кода
    confirm_verification_code()

def enter_phone_number(phone_number):
    phone_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, '//input[@data-qa="magritte-phone-input-national-number-input"]')) 
    )
    phone_input.send_keys(phone_number)
    
    next_button = driver.find_element(By.XPATH, '//span[contains(@class, "magritte-button__label___zplmt_7-0-6") and text()="Дальше"]')
    next_button.click()

def confirm_verification_code():
    code_input = WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.XPATH, '//input[@data-qa="applicant-login-input-otp"]'))
    )
    confirmation_code = input("Введите код подтверждения: ")
    code_input.send_keys(confirmation_code)

def find_jobs():

    # 1. Изучение профиля
    resume_button = WebDriverWait(driver, 10).until(
             EC.element_to_be_clickable((By.XPATH, '//span[@data-qa="mainmenu_profileAndResumes"]'))
        )
    resume_button.click()

    # 3. Изучение профиля
    profile_info = WebDriverWait(driver, 20).until(
        EC.presence_of_element_located((By.XPATH, '//*[@data-qa="resume"]'))
    ).text

    search_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, '//button[@data-qa="searchVacancy-button"]'))
    )
    search_button.click()

    # 4. Поиск релевантных вакансий
    search_query = input("Введите вакансию: ")
    search_box = WebDriverWait(driver, 5).until(
        EC.presence_of_element_located((By.XPATH, '//input[@data-qa="search-input"]'))
    )
    search_box.send_keys(search_query)

    search_button = WebDriverWait(driver, 4).until(
        EC.element_to_be_clickable((By.XPATH, '//button[@data-qa="search-button"]'))
    )
    search_button.click()

    # 5. Извлечение информации о вакансиях
    jobs = WebDriverWait(driver, 20).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, '[data-qa="vacancy-serp__vacancy"]'))
    )

# Цикл по первым трём элементам вакансий
    for job in jobs[:3]:
        try:
        # Извлечение названия вакансии
            job_title = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//h2[@data-qa="serp-item__title-text"]'))
            ).text

            # Извлечение зарплаты
            salary = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//span[@data-qa="vacancy-serp__vacancy-compensation"]'))
            ).text

            # Извлечение требований к опыту
            experience = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//span[@data-qa="vacancy-serp__vacancy-work-experience"]'))
            ).text

            # Извлечение частоты выплат
            payment_frequency = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//span[@data-qa="vacancy-serp__vacancy-compensation-frequency"]'))
            ).text

            # Извлечение имени работодателя
            employer_name = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//a[@data-qa="vacancy-serp__vacancy-employer"]'))
            ).text

            # Извлечение местоположения
            location = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.XPATH, '//span[@data-qa="vacancy-serp__vacancy-address"]'))
            ).text

            # Вывод всей собранной информации
            print(f"Название вакансии: {job_title}")
            print(f"Заработная плата: {salary}")
            print(f"Требуемый опыт: {experience}")
            print(f"Частота выплат: {payment_frequency}")
            print(f"Работодатель: {employer_name}")
            print(f"Местоположение: {location}")
            print("-" * 50)

            for attempt in range(3):
                apply_button = WebDriverWait(driver, 10).until(
                    EC.element_to_be_clickable((By.XPATH, '//button[@data-qa="vacancy-serp__vacancy_response"]'))
                )
                apply_button.click()
                print(f"Успешно подана заявка на {job_title} при попытке {attempt + 1}")
                break 

        except Exception as e:
            print(f"Ошибка при получении информации о вакансии: {str(e)}")


        submit_app_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//a[@data-qa="vacancy-serp__vacancy_response"]')))
        submit_app_button.click()


        app_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//button[@data-qa ="add-cover-letter"]'))
        )
        app_button.click()


        # 7. Ввод сопроводительного письма
        cover_letter_input = WebDriverWait(driver, 20).until(
            EC.presence_of_element_located((By.XPATH, '//textarea[@data-qa="vacancy-response-popup-form-letter-input"]')))
        cover_letter = "Я заинтересован в данной вакансии и считаю, что обладаю необходимыми навыками."
        cover_letter_input.send_keys(cover_letter)

        # 8. Отправка отклика
        submit_application_button = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, '//button[@data-qa = "vacancy-response-submit-popup"]')))
        submit_application_button.click()
        print(f"Отклик отправлен на вакансии.")

# Выполнение логики входа и поиска вакансий
login_hh()
find_jobs()
driver.quit()
