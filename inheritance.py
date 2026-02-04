class Animal:
    def speak(self):
        print("Animal speaks")

class dog(Animal):
    def speak(self):
        print("Dog barks")

pet=dog()
pet.speak()