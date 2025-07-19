class Student:
    # Constructor to initialize the student object
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method to Welcome the student
    def welcome(self):
        print(f"Welcome {self.name} to the ACS Colleage!")

s1 = Student("Sumit", 20)
print(s1.name, s1.age)
s1.welcome()
s1.age = 21  # Update age
print(f"{s1.name} is now {s1.age} years old.")
print(s1.name, s1.age)