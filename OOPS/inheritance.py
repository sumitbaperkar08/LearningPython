# Example of Multiple inheritance
# First parent class
class Father:
    def skills(self):
        print("Father: Knows gardening and carpentry")

# Second parent class
class Mother:
    def skills(self):
        print("Mother: Knows cooking and painting")

# Child class inherits from both
class Child(Father, Mother):
    def own_skills(self):
        print("Child: Knows coding")

# Create object of Child
c = Child()
c.skills()        # This case father's skills called first due to method resolution order (MRO)
c.own_skills()    # Child's own method