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

# deleting attribute #s1.name
del s1.name
# Attempting to access deleted attribute
try:
    print(s1.name)
except AttributeError:
    print("Attribute 'name' has been deleted.")

# deleting the object #s1
del s1
# Attempting to access deleted object   
try:
    print(s1.name)
except NameError:
    print("Object 's1' has been deleted and cannot be accessed.")
