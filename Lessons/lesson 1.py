# родитель, суперкласс
class Car:
      # инициализатор объектов
    def __init__(self, color, model):
        self.color = color
        self.model = model

    def drive(self, location):
        print(f"car {self.model} is driving in {location}")

car_honda = Car(color="red", model="Honda")
car_subaru = Car(color="black", model="subaru")

car_honda.drive("Bishkek")
print(car_honda)
print(car_subaru)
print(car_honda.model)
print(car_subaru.color)
print(car_honda.model == car_subaru.model)

# дочерний, подкласс, потомок
class Bus(Car):
    def __init__(self, color, model, seats):
        super().__init__(color, model)
        self.seats = seats
    def drive(self, location):
        print(f"Bus {self.model} is driving in {location}")

    def test_bus(self):
        print(f"Bus test {self.model}")

bus_1 = Bus ("green", "Isuzu", "40")
print(bus_1.seats)
print(bus_1.color)
bus_1.drive("Bishkek")
bus_1.test_bus()













#
# class Animal:
#     def __init__(self, name, species, age):
#         self.name = name
#         self.species = species
#         self.age = age
#
#     def introduce(self):
#         print(f"Меня зовут {self.name}, я {self.species}, мне {self.age} лет")
#
# animal1 = Animal("Шарик", "собака", "5")
# animal2 = Animal("Дейзи", "кошка", "6")
#
# print("Имя", animal1.name)
# print("Порода", animal1.species)
# print("Возраст", animal1.age)
# print()
#
# print("Имя", animal2.name)
# print("Порода", animal2.species)
# print("Возраст", animal2.age)
# print()
#
# animal1.introduce()
# animal2.introduce()


# class Person:
#     def __init__(self, name, age, higher_education):
#         self.name = name
#         self.age = age
#         self.higher_education = higher_education
#
#     def introduce(self):
#         education_status = "Есть высшее образование" if self.higher_education else "Нет высшего образования"
#         print(f"Привет! Меня зовут {self.name}, мне {self.age}, у меня {self.higher_education} ")
#
# person1 = Person("Мадина", "22", "True")
# person2 = Person("Акылай", "17", "False")
# person3 = Person("Арина", "19", "False")
#
# print("Имя:", person1.name)
# print("Возраст", person1.age)
# print("Образование:", person1.higher_education)
# print()
#
# print("Имя:", person2.name)
# print("Возраст:", person2.age)
# print("Образование:", person2.higher_education)
# print()
#
# print("Имя:", person3.name)
# print("Возраст:", person3.age)
# print("Образование:", person3.higher_education)
# print()
#
# person1.introduce()
# person2.introduce()
# person3.introduce()