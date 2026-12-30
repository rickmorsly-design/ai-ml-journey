from model import Student
students = [
    Student("abel", 20, "software", 90),
    Student("yaphet", 22, "Electro mechanical", 89),
    Student("henok", 22, "Environmental", 80),]
def view_students(students):
    for student in students:
      print("Name:",student.Name)
      print("Age:",student.Age)
      print("Department:",student.Department)
      print("grade:",student.grade)
def add_student(students):
    name = input("Name: ")
    age = int(input("Age: "))
    department = input("Department: ")
    grade = float(input("Grade: "))
    students.append(Student(name, age, department, grade))
    print("Student added.")
def update_student(students):
    name = input("Name of the student to update: ")
    for student in students:
        if student.Name == name:
            student.grade = float(input("New grade: "))
            print("Updated.")
            return
    print("Student not found.")
def delete_student(students):
    name = input("Name of the student to delete: ")
    for student in students:
        if student.Name == name:
            students.remove(student)
            print("Student deleted.")
            return
    print("Student not found.")
menu = {"1": "Add student", "2": "View students", "3": "Update student grade", "4": "Delete student", "5": "Exit"}
while True:
    print()
    for key, value in menu.items():
        print(key, value)
    choice = input("Choose: ")

    if choice == "1":
        add_student(students)
    elif choice == "2":
        view_students(students)
    elif choice == "3":
        update_student(students)
    elif choice == "4":
        delete_student(students)
    elif choice == "5":
        break
    else:
        print("Invalid choice.")
