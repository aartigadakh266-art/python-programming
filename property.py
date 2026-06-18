class Student:
    def __init__(self,phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
        
    @property
    def percentage(self):
        return str((self.phy+ self.chem+ self.math)/3) + "%"
    
Stud1  = Student(96,98,95)
print(Stud1.percentage)

Stud1.phy = 86
print(Stud1.percentage)


        