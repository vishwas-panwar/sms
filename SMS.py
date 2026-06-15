class Student:
    def __init__(self, student_id, name, age, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.marks = marks

    def display(self):
        print("ID:",self.student_id)
        print("Name:",self.name)
        print("Age:",self.age)
        print("Marks:",self.marks)
        # print("-" * 30)


class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self):
        student_id = input("Enter Student ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        marks = float(input("Enter Marks: "))

        student = Student(student_id, name, age, marks)
        self.students.append(student)
        print("Student added successfully!")

    def view_students(self):
        for student in self.students:
            student.display()

    def search_student(self):
        student_id = input("Enter Student ID to search: ")

        for student in self.students:
            if student.student_id == student_id:
                print("Student Found:")
                student.display()
            else:
                print('Student not found')
                
                # return


    def update_marks(self):
        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student.student_id == student_id:
                new_marks = float(input("Enter new marks: "))
                student.marks = new_marks
                print("Marks updated successfully!")
                # return
            else:
                print("Student not found.")

        

    def delete_student(self):
        student_id = input("Enter Student ID: ")

        for student in self.students:
            if student.student_id == student_id:
                self.students.remove(student)
                print("Student deleted successfully!")
                # return
            else:
                print("Student not found.")

        

    def highest_marks_student(self):
        topper = self.students[0]

        for student in self.students:
            if student.marks > topper.marks:
                topper = student

        print("Student with Highest Marks:")
        topper.display()


# Main Program
sms = StudentManagementSystem()

while True:
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Highest Marks Student")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        sms.add_student()
    elif choice == "2":
        sms.view_students()
    elif choice == "3":
        sms.search_student()
    elif choice == "4":
        sms.update_marks()
    elif choice == "5":
        sms.delete_student()
    elif choice == "6":
        sms.highest_marks_student()
    elif choice == "7":
        print("Exiting...")
        break
    else:
        print("Invalid choice! Please try again.")