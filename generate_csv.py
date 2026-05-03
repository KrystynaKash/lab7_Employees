import csv
from faker import Faker
from datetime import datetime
import random

fake = Faker('uk_UA') # Ініціалізація генератора з українською локалізацією

male_patronymics = [
    "Володимирович", "Олександрович", "Андрійович", "Іванович", "Сергійович",
    "Миколайович", "Петрович", "Дмитрович", "Вікторович", "Юрійович",
    "Борисович", "Євгенович", "Михайлович", "Романович", "Тарасович",
    "Антонович", "Васильович", "Геннадійович", "Олегович", "Станіславович",
    "Павлович", "Ігорович", "Кирилович", "Максимович"
]

female_patronymics = [
    "Володимирівна", "Олександрівна", "Андріївна", "Іванівна", "Сергіївна",
    "Миколаївна", "Петрівна", "Дмитрівна", "Вікторівна", "Юріївна",
    "Борисівна", "Євгенівна", "Михайлівна", "Романівна", "Тарасівна",
    "Антонівна", "Василівна", "Геннадіївна", "Олегівна", "Станіславівна",
    "Павлівна", "Ігорівна", "Кирилівна", "Максимівна"
]

def generate_employee():
    gender = "Чоловіча" if random.random() < 0.6 else "Жіноча" # Генеруємо число 0..1, якщо воно < 0.6 (60%) - буде чоловік
    
    if gender == "Чоловіча":
        first_name = fake.first_name_male()
        last_name = fake.last_name_male()
        patronymic = random.choice(male_patronymics)
    else:
        first_name = fake.first_name_female()
        last_name = fake.last_name_female()
        patronymic = random.choice(female_patronymics)
    
    # Генерація випадкової дати у заданому діапазоні (обмеження 28 днями для уникнення помилок з лютим)
    birth_year = random.randint(1946, 2011)
    birth_month = random.randint(1, 12)
    birth_day = random.randint(1, 28)
    birth_date = datetime(birth_year, birth_month, birth_day).date()
    
    # Посада, місто, адреса, телефон, email
    position = fake.job()
    city = fake.city()
    address = fake.address().replace('\n', ', ') # Очищення адреси від символів переносу рядка
    phone = fake.phone_number()
    email = fake.email()
    
    return [
        last_name, first_name, patronymic, gender,
        birth_date.strftime("%d.%m.%Y"), position, city, address, phone, email
    ]

# Створення CSV
filename = "employees.csv"
with open(filename, 'w', newline='', encoding='utf-8') as f: # Відкриття файлу з параметром newline='', щоб уникнути порожніх рядків
    writer = csv.writer(f, delimiter=';')
    writer.writerow(["Прізвище", "Ім'я", "По батькові", "Стать", "Дата народження",
                     "Посада", "Місто проживання", "Адреса проживання", "Телефон", "Email"])
    
    for _ in range(500):
        writer.writerow(generate_employee())

print("CSV файл створено успішно!")