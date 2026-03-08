import json #import libraries
import os

class Student: # this class stores student details 
    def __init__(self, sid, name, grade): #constructor with different parameters of a student
        self.sid = sid
        self.name = name
        self.grade = grade

    def to_dict(self): #dictionary method to convert student object to dictionary for json serialization
        return {
            "id": self.sid,
            "name": self.name,
            "grade": self.grade
        }


class StudentManager: #this class manages student records and file operations
    def __init__(self, filename="students.json"): #constructor with default filename for storing student records
        self.filename = filename
        self.students = []
        self.load_students()

    
    def load_students(self): #method to load students from file      
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                data = json.load(file)
                for s in data:
                    self.students.append(Student(s["id"], s["name"], s["grade"]))

    
    def save_students(self): #method to save students to file
        with open(self.filename, "w") as file:
            json.dump([s.to_dict() for s in self.students], file, indent=4)

   
    def add_student(self): #method to add a new student record
        sid = input("Enter ID: ")

        # unique id validation
        for s in self.students:
            if s.sid == sid:
                print("ID already exists ")
                return

        name = input("Enter Name: ")
        grade = input("Enter Grade: ")

        student = Student(sid, name, grade)
        self.students.append(student)

        self.save_students()
        print(" Student added ")

   
    def list_students(self): #method to list all student records
        if not self.students:
            print("No records found")
            return

        print("\n------ Student Records ------")
        for s in self.students:
            print(f"ID: {s.sid} | Name: {s.name} | Grade: {s.grade}")

    
    def update_student(self): #method to update an existing student record
        sid = input("Enter ID to update: ")

        for s in self.students:
            if s.sid == sid:
                s.name = input("Enter new name: ")
                s.grade = input("Enter new grade: ")

                self.save_students()
                print(" Student updated")
                return

        print(" Student not found")
    
    def search_student(self): #method to search for a student record by ID
        sid = input("Enter ID to search: ")

        for s in self.students:
            if s.sid == sid:
                print("Student Found")
                print(s.sid, s.name, s.grade)
                return

        print("Student not found")

   
    def delete_student(self): #method to delete a student record by ID
        sid = input("Enter ID to delete: ")

        for s in self.students:
            if s.sid == sid:
                self.students.remove(s)

                self.save_students()
                print(" Student deleted")
                return

        print(" Student not found")


# CLI Menu
def main():
    manager = StudentManager()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. List Students")
        print("3. Update Student")
        print("4. Search Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            manager.add_student()

        elif choice == "2":
            manager.list_students()

        elif choice == "3":
            manager.update_student()

        elif choice == "4":
            manager.search_student()

        elif choice == "5":
            manager.delete_student()

        elif choice == "6":
            print("Exiting program...")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()