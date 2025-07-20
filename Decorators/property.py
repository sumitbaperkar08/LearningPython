class Student:
    def  __init__(self,name,Phy,Che,Math):
        self.name = name
        self.Phy = Phy
        self.Che = Che
        self.Math = Math

    @property
    def percentage(self):
        return str((self.Phy + self.Che + self.Math) / 3) + "%"

s1 = Student("Sumit", 90, 80, 85)
print(s1.name)  # Output: Sumit
print(s1.percentage)  # Output: 85.0%

s1.Phy = 95  # Changing Physics marks
print(s1.percentage)  # Output: 86.66666666666667%