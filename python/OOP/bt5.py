# Viết class Animal → kế thừa Dog, Cat.
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

    def make_sound(self):
        pass
class Dog(Animal):
    def make_sound(self):
        print("Woof!")
class Cat(Animal):
    def make_sound(self):
        print("Meow!")

dog = Dog("Buddy", 3)
dog.display_info()
dog.make_sound()

cat = Cat("Whiskers", 2)
cat.display_info()
cat.make_sound()

