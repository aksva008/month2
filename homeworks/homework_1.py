class Person:
    def __init__(self, name, birth_date, occupation, higher_education):
        self.name = name
        self.birth_date = birth_date
        self.occupation = occupation

    def introduce(self):
        print(f"Привет! Меня зовут {self.name}. Я родился {self.birth_date}."
              f"Моя профессия {self.occupation}")

person1 = Person("Алина", "12.06.2005", "Стоматолог", "True")
person2 = Person("Арина", "17.08.2006", "Архитектор", "False")
person3 = Person("Мадина", "21.03.2001", "Бухгалтер", "True")

print("Имя:", person1.name)
print("Возраст:", person1.birth_date)
print("Профессия:", person1.occupation)
print("Образование:", person1.higher_education)
print()

print("Имя:", person2.name)
print("Возраст:", person2.birth_date)
print("Профессия:", person2.occupation)
print("Образование:", person2.higher_education)
print()

print("Имя:", person3.name)
print("Возраст:", person3.birth_date)
print("Профессия:", person3.occupation)
print("Образование:", person3.higher_education)
print()

person1.introduce()
person2.introduce()
person3.introduce()