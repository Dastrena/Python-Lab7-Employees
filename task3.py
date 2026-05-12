import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# Налаштування стилю (якщо у вас встановлено seaborn, можна додати plt.style.use('seaborn-v0_8'))
plt.style.use('ggplot') 

def calculate_age(birth_str):
    try:
        birth = datetime.strptime(birth_str, "%d.%m.%Y")
        today = datetime.today()
        return today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
    except:
        return 0

def analyze_data():
    try:
        df = pd.read_csv('employees.csv')
        print("Ok")
        
        df['Вік'] = df['Дата народження'].apply(calculate_age)
        bins = [0, 18, 45, 70, 120]
        labels = ['Молодше 18', '18-45 років', '45-70 років', 'Старше 70']
        df['Категорія'] = pd.cut(df['Вік'], bins=bins, labels=labels, right=False)

        # КОЛЬОРИ
        GENDER_COLORS = {'Чоловіча': '#5DADE2', 'Жіноча': '#EC7063'}
        CATEGORY_COLOR = '#58D68D'

        # --- ГРАФІК 1: КРУГОВА ДІАГРАМА СТАТІ ---
        plt.figure(figsize=(8, 6))
        gender_counts = df['Стать'].value_counts()
        plt.pie(gender_counts, labels=gender_counts.index, autopct='%1.1f%%', 
                startangle=140, colors=[GENDER_COLORS[x] for x in gender_counts.index],
                explode=(0.05, 0), shadow=True)
        plt.title("Розподіл співробітників за статтю", fontsize=14, fontweight='bold')
        plt.show()

        # --- ГРАФІК 2: СТОВПЧИКОВА ДІАГРАМА ВІКУ ---
        plt.figure(figsize=(10, 6))
        age_counts = df['Категорія'].value_counts().reindex(labels)
        age_counts.plot(kind='bar', color=CATEGORY_COLOR, edgecolor='black', alpha=0.8)
        plt.title("Кількість співробітників за віковими категоріями", fontsize=14, fontweight='bold')
        plt.xlabel("Вікова група", fontsize=12)
        plt.ylabel("Кількість осіб", fontsize=12)
        plt.xticks(rotation=0)
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.show()

        # --- ГРАФІК 3: ГРУПОВА ДІАГРАМА (СТАТЬ + ВІК) ---
        gender_age_counts = df.groupby(['Категорія', 'Стать'], observed=False).size().unstack(fill_value=0)
        
        ax = gender_age_counts.plot(kind='bar', figsize=(12, 7), 
                                    color=[GENDER_COLORS['Чоловіча'], GENDER_COLORS['Жіноча']],
                                    edgecolor='black', alpha=0.85)
        
        plt.title("Розподіл статі всередині вікових категорій", fontsize=14, fontweight='bold')
        plt.xlabel("Вікова група", fontsize=12)
        plt.ylabel("Кількість осіб", fontsize=12)
        plt.legend(title="Стать", shadow=True)
        plt.xticks(rotation=0)
        plt.grid(axis='y', linestyle='--', alpha=0.5)
        
        # Додаємо цифри над стовпчиками для краси
        for p in ax.patches:
            ax.annotate(str(int(p.get_height())), (p.get_x() + 0.05, p.get_height() + 1))
            
        plt.show()

    except FileNotFoundError:
        print("Помилка: Файл employees.csv не знайдено.")
    except Exception as e:
        print(f"Виникла помилка: {e}")

if __name__ == "__main__":
    analyze_data()