class Student:
    # Constructor to input the Student Name and Marks of Physics, Chemistry, and Mathematics
    def __init__(self, name, Marks):
        self.name = name
        self.Marks = Marks

    # Method to calculate the average marks
    def get_avg(self):
        return sum(self.Marks) / len(self.Marks)

s1 = Student("Sumit", [85, 90, 95])
print(f"Student Name: {s1.name}")
print(f"Average Marks: {s1.get_avg():.2f}")