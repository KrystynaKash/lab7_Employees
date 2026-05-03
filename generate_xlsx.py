import pandas as pd
from datetime import datetime
import os

csv_file = "employees.csv"
xlsx_file = "employees.xlsx"

try:
    df = pd.read_csv(csv_file, delimiter=';', encoding='utf-8')
except Exception as e:
    print(f"Помилка при відкритті CSV: {e}")
    exit()

# Функція розрахунку віку
def calculate_age(birth_str):
    birth_date = datetime.strptime(birth_str, "%d.%m.%Y").date()
    today = datetime.now().date()
    age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
    return age
# Створення нової колонки 'Вік' шляхом застосування функції до кожного рядка колонки народження
df['Вік'] = df['Дата народження'].apply(calculate_age)
df.insert(0, '№', range(1, len(df) + 1))
# Створюємо Excel
with pd.ExcelWriter(xlsx_file, engine='openpyxl') as writer:
    # Запис повного набору даних на перший аркуш
    df.to_excel(writer, sheet_name='all', index=False)
    short_columns = ['№', 'Прізвище', "Ім'я", 'По батькові', 'Дата народження', 'Вік']
    short_df = df[short_columns]
    # Фільтрація DataFrame за допомогою булевих масок для створення вікових груп:
    short_df[short_df['Вік'] < 18].to_excel(writer, sheet_name='younger_18', index=False)
    short_df[(short_df['Вік'] >= 18) & (short_df['Вік'] <= 45)].to_excel(writer, sheet_name='18-45', index=False)
    short_df[(short_df['Вік'] > 45) & (short_df['Вік'] <= 70)].to_excel(writer, sheet_name='45-70', index=False)
    short_df[short_df['Вік'] > 70].to_excel(writer, sheet_name='older_70', index=False)

print("Ok")