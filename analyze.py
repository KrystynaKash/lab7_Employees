import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

csv_file = "employees.csv"

try:
    df = pd.read_csv(csv_file, delimiter=';', encoding='utf-8')
    print("Ok")
except Exception as e:
    print(f"Помилка при відкритті CSV: {e}")
    exit()

# Повторне використання функції розрахунку віку для актуалізації даних на момент запуску
def calculate_age(birth_str):
    birth_date = datetime.strptime(birth_str, "%d.%m.%Y").date()
    today = datetime.now().date()
    return today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))

df['Вік'] = df['Дата народження'].apply(calculate_age)

#Стать
gender_count = df['Стать'].value_counts()
print("\nКількість за статтю:")
print(gender_count)
# Побудова стовпчастої діаграми розподілу статі
gender_count.plot(kind='bar', title='Співвідношення чоловіків і жінок')
plt.show()

#Вікові категорії
bins = [0, 18, 45, 70, 120]
labels = ['younger_18', '18-45', '45-70', 'older_70']
# right=False означає, що ліва межа входить в інтервал, а права - ні )
df['age_group'] = pd.cut(df['Вік'], bins=bins, labels=labels, right=False)
# Підрахунок кількості людей у кожній категорії з сортуванням за порядком категорій
age_count = df['age_group'].value_counts().sort_index()
print("\nКількість за віковими категоріями:")
print(age_count)

age_count.plot(kind='bar', title='Вікові категорії')
plt.show()

#Стать + вік
cross = pd.crosstab(df['age_group'], df['Стать']) # Таблиця спряженості: рядки - категорії віку, стовпці - стать
print("\nСтать по вікових категоріях:")
print(cross)
# Візуалізація групованої діаграми, де для кожної вікової категорії є два окремі стовпчики (Ч/Ж)
cross.plot(kind='bar', title='Стать по вікових категоріях')
plt.show()