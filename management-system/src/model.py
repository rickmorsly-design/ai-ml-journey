class Student:
     def __init__(self,Name,Age,Department,grade):
          self.Name=Name
          self.Age=Age
          self.Department=Department
          self.grade=grade
     def display(self):
          print("Name:",self.Name)
          print("Age:",self.Age)
          print("Department:",self.Department)
          print("Grade:",self.grade)