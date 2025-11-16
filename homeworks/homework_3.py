class Person:
    def __init__(self, name, age, occupation, higher_education):
        self.name = name
        self.age = age
        self.__occupation = occupation
        self.__higher_education = higher_education

    def introduce(self):
        edu = "есть высшее образование" if self.__higher_education else "нет высшего образования"
        print(f"Привет! Меня зовут {self.name}, мне {self.age} лет, я {self.__occupation}, у меня {edu}.")

    @property
    def higher_occupetion(self):
        return self.__higher_education

    @property
    def occupation(self):
        return self.__occupation

class Classmate(Person):
    def __init__(self, name, age, occupation, higher_education, university):
        super().__init__(name, age, occupation, higher_education)
        self.university = university

    def introduce(self):
        edu = "есть высшее образование" if self.higher_occupetion else "нет высшего образования"
        print(f"Я однокурсник {self.name}, учусь в {self.university}, будущая профессия — {self.occupation}, и у меня {edu}.")

class Friend(Person):
    def __init__(self, name, age, occupation, higher_education, hobby):
        super().__init__(name, age, occupation, higher_education)
        self.hobby = hobby

    def introduce(self):
        edu = "есть высшее образование" if self.higher_occupetion else "нет высшего образования"
        print(f"Я {self.name}, мой возраст {self.age}, я {self.occupation}, люблю {self.hobby}, и у меня {edu}.")

p1 = Person("Акылай", 20, "программист", True)
p2 = Classmate("Али", 19, "дизайнер", False, "КГТУ")
p3 = Friend("Айдана", 21, "врач", True, "петь")

people = [p1, p2, p3]

for person in people:
    person.introduce()
