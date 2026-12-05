class Animal:
    def speak(self):
        print("Animal Speak")
class Dog(Animal):
    def speak(self):
        print("Dog Barks")
dog = Dog()
dog.speak()