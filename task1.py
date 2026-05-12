import csv
import random
from faker import Faker

fake = Faker(locale='uk_UA')

# Словники по батькові (по 20 шт)
m_mid = ["Олександрович", "Іванович", "Петрович", "Миколайович", "Сергійович", "Андрійович", "Юрійович", "Дмитрович", "Васильович", "Віталійович", "Михайлович", "Степанович", "Богданович", "Ярославович", "Ігорович", "Романович", "Володимирович", "Максимович", "Олегович", "Артемович"]
f_mid = ["Олександрівна", "Іванівна", "Петрівна", "Миколаївна", "Сергіївна", "Андріївна", "Юріївна", "Дмитрівна", "Василівна", "Віталіївна", "Михайлівна", "Степанівна", "Богданівна", "Ярославівна", "Ігорівна", "Романівна", "Володимирівна", "Максимівна", "Олегівна", "Артемівна"]

def main():
    header = ["Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження", "Посада", "Місто проживання", "Адреса проживання", "Телефон", "E-mail"]
    data = []
    
    # 60% чоловіків (300) та 40% жінок (200)
    genders = (['Чоловіча'] * 300) + (['Жіноча'] * 200)
    random.shuffle(genders)

    for gender in genders:
        if gender == 'Чоловіча':
            first, last = fake.first_name_male(), fake.last_name_male()
            mid = random.choice(m_mid)
        else:
            first, last = fake.first_name_female(), fake.last_name_female()
            mid = random.choice(f_mid)
        
        # Діапазон років 1946-2011
        birth = fake.date_of_birth(minimum_age=15, maximum_age=80).strftime("%d.%m.%Y")
        
        data.append([last, first, mid, gender, birth, fake.job(), fake.city(), fake.street_address(), fake.phone_number(), fake.email()])

    with open('employees.csv', 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(data)
    print("CSV створено: employees.csv")

if __name__ == "__main__":
    main()