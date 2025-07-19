# Example of Multi level inheritance
# Base class (Grandparent)
class Animal:
    def eat(self):
        print("Animal is eating")

# Intermediate class (Parent)
class Dog(Animal):
    def bark(self):
        print("Dog is barking")

# Derived class (Child)
class Puppy(Dog):
    def weep(self):
        print("Puppy is weeping")

# Create an object of Puppy
puppy1 = Puppy()
puppy1.eat()   # Inherited from Animal
puppy1.bark()  # Inherited from Dog
puppy1.weep()  # Defined in Puppy
