class Student:
    name = "Anonymous"

    @classmethod # Use classmethod to change the class variable name
    def change_name(cls, new_name):
        cls.name = new_name

Stu1 = Student()
Stu1.change_name("Sumit Baperkar")
print(Stu1.name)  # Output: Sumit Baperkar
print(Student.name)  # Output: Sumit Baperkar