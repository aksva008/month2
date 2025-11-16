class Pet:
    def __init__(self, name, age, animal_type):
        self.name = name
        self.age = age
        self.animal_type= animal_type

    def introduce(self):
        print(f"Это {self.name},ему {self.age} года и он {self.animal_type}")

a = Pet("Barsik", 3, "собака")
a2 = Pet("Mursik", 2, "Кот")

a.introduce()
a2.introduce()
