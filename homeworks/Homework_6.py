class Distance:
    def __init__(self, value, unit)-> None:
        self.value = value
        self.unit = unit

    def __str__(self) -> str:
        return f"{self.value=}, {self.unit}"

    def __add__(self, obj):
        if self.unit == obj.unit:
            return f"{self.value + obj.value} {self.unit}"
        elif obj.unit == "killometers":
            return f"{self.value + (obj.value * 1000)} {self.unit}"
        elif obj.unit == "meters":
            return f"{self.value + (obj.value / 1000)} {self.unit}"

    def __sub__(self, obj):
        if self.unit == obj.unit:
            return f"{self.value - obj.value} {self.unit}"
        elif obj.unit == "killometers":
            return f"{self.value - (obj.value * 1000)} {self.unit}"
        elif obj.unit == "meters":
            return f"{self.value - (obj.value / 1000)} {self.unit}"

a1 = Distance(1, "killometers")
a2 = Distance(1200, "meters")
a3 = Distance(13, "killometers")

print(a1)
print(a2 + a3)
print(a3 - a2)