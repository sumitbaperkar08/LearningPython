# Example of Single level inheritance
# Parent class
class Animal:
    def speak(self):
        print("The animal makes a sound")

# Child class inherits from Animal
class Dog(Animal):
    def bark(self):
        print("The dog barks")

# Create an object of Dog
dog1 = Dog()
dog1.speak()  # Inherited from Animal
dog1.bark()   # Defined in Dog