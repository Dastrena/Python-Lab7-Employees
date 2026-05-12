import pandas as pd
from datetime import datetime
import os  # Додаємо цей модуль для відкриття файлу

def calculate_age(birth_str):
    try:
        birth = datetime.strptime(birth_str, "%d.%m.%Y")
        today = datetime.today()
        return today.year - birth.year - ((today.month, today.day) < (birth.month, birth.day))
    except:
        return 0

def create_xlsx():
    filename = 'employees.xlsx'
    csv_source = 'employees.csv'
    
    try:
        # 1. Читаємо дані з CSV
        df = pd.read_csv(csv_source)
        df['Age'] = df['Дата народження'].apply(calculate_age)
        
        # 2. Створюємо XLSX з аркушами
        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            # Аркуш "all" (видаляємо допоміжну колонку Age перед записом)
            df.drop(columns=['Age']).to_excel(writer, sheet_name='all', index=False)
            
            # Фільтрація по категоріях на окремі аркуші
            df[df['Age'] < 18].to_excel(writer, sheet_name='younger_18', index=False)
            df[(df['Age'] >= 18) & (df['Age'] <= 45)].to_excel(writer, sheet_name='18-45', index=False)
            df[(df['Age'] > 45) & (df['Age'] <= 70)].to_excel(writer, sheet_name='45-70', index=False)
            df[df['Age'] > 70].to_excel(writer, sheet_name='older_70', index=False)
            
        print("Ok")
        
        # 3. АВТОМАТИЧНЕ ВІДКРИТТЯ ФАЙЛУ
        print(f"Відкриваю {filename}...")
        if os.name == 'nt': # Для Windows
            os.startfile(filename)
        else: # Для macOS/Linux
            os.system(f'open "{filename}"')
            
    except FileNotFoundError:
        print(f"Повідомлення про відсутність, або проблеми при відкритті файлу {csv_source}")
    except Exception as e:
        print(f"Повідомлення про неможливість створення XLSX файлу: {e}")

if __name__ == "__main__":
    create_xlsx()