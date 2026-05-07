class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name} is eating.")

    def sleep(self):
        print(f"{self.name} is sleeping.")


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def bark(self):
        print(f"{self.name} is barking.")

    def play(self):
        print(f"{self.name} is playing.")


# Test
dog = Dog("Buddy", 3, "Golden Retriever")
dog.eat()
dog.sleep()
dog.bark()
dog.play()
```

Kodda `Animal` classi `Dog` classidan inherit qiladi. `Dog` classi `Animal` classining `eat` va `sleep` metodlarini o'zlashtiradi. `Dog` classida `bark` va `play` metodlari ham mavjud. `super().__init__(name, age)` satrida `Animal` classining `__init__` metodining o'zlashtirilgan versiyasiga murojaat qilinadi.
