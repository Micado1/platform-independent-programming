
import datetime

# Ввод данных от пользователя
name = input("Введите ваше имя: ")
surname = input("Введите вашу фамилию: ")

# Год рождения
birth_year = int(input("Введите ваш год рождения: "))

# Рост в сантиметрах
height = float(input("Введите ваш рост в сантиметрах: "))

# Вычисление возраста
current_year = datetime.datetime.now().year  # получаем текущий год
age = current_year - birth_year

# Форматированный вывод в рамке
print("\n" + "=" * 50)
print("              ЛИЧНАЯ ВИЗИТКА")
print("=" * 50)
print(f"= Имя:           {name:<30} =")
print(f"= Фамилия:       {surname:<30} =")
print(f"= Год рождения:  {birth_year:<30} =")
print(f"= Рост:          {height} {'см':<25}=")
print(f"= Возраст:       {age} {'лет':<28}=")
print("=" * 50)
