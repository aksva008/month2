class Person:
    def __init__(self, name, age, occupation):
        self.name = name
        self.age = age
        self.occupation = occupation

    def introduce(self):
        print(f"Привет! Меня зовут {self.name}, мне {self.age} лет."
              f"Моя профессия {self.occupation}")


class Classmate(Person):
    def __init__(self, name, age, occupation, group_name):
        super().__init__(name, age, occupation)
        self.group_name = group_name

    def introduce(self):
        print(f"Привет! Меня зовут {self.name}, мне {self.age} лет, "
              f"моя профессия {self.occupation}, учусь в группе {self.group_name}")


class Friend(Person):
    def __init__(self, name, age, occupation, hobby):
        super().__init__(name, age, occupation)
        self.hobby = hobby

    def introduce(self):
        print(f"Привет! Меня зовут {self.name}, мне {self.age} лет, "
              f"моя профессия {self.occupation}, а мое хобби {self.hobby}")

class Best_friend(Friend):
    def __init__(self, name, age, occupation, hobby, shared_memory):
        super().__init__(name, age, occupation, hobby)
        self.shared_memory

    def introduce(self):
        print(f"Привет! Меня зовут {self.name}, мне {self.age} лет, "
              f"моя профессия {self.occupation}, а мое хобби {self.hobby}, "
              f"у меня есть общее ыоспоминание с {self.shared_memory}")

c1 = Classmate("Акылай", "17", "Бекенд-разработчик", "Geeks 60-1B30092025")
c2 = Classmate("Зарина", "17", "UX-UI-designer", "UXDesign Community")

f1 = Friend("Айдин", "19", "Бекенд-разработчик", "играть в CS")
f2 = Friend("Дария", "18", "Продюссер", "Фотографировать")

b = Best_friend("Alina", "19", "Doctor", "videogames", "lol")

c1.introduce()
c2.introduce()
f1.introduce()
f2.introduce()
Best_friend.introduce()





# c1 = Classmate("Акылай", "17", "Бекенд-разработчик", "Geeks 60-1B30092025")
# c2 = Classmate("Зарина", "17", "UX-UI-designer", "UXDesign Community")
#
# f1 = Friend("Айдин", "19", "Бекенд-разработчик", "играть в CS")
# f2 = Friend("Дария", "18", "Продюссер", "Фотографировать")
#
# c1.introduce()
# c2.introduce()
# f1.introduce()
# f2.introduce()
