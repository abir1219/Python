class Animal:
    def speak(self):
        print("Animal Sound")

class Dog(Animal):
    def bark(self):
        print("Dog barks")

    def speak(self):
        super().speak()
        print("Dog Spea")


obj = Dog()
#obj1 = Animal()
obj.bark()
obj.speak()
#obj1.speak()
