class Student:
    # Constructor to initialize the student object
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method to Welcome the student
    def welcome(self):
        print(f"Welcome {self.name} to the ACS Colleage!")

    # Static method to print college name
    @staticmethod
    def College():
        print("ACS College")

s1 = Student("Sumit", 20)
print(s1.name, s1.age)
s1.welcome()
Student.College()