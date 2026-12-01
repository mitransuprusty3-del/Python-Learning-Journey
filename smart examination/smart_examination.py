import json
subjects = ["maths", "as", "dc", "english", "python","c"]

class Student:
    def __init__(self, name, roll_no, branch, semester, mark):
        self.name = name
        self.roll_no = roll_no
        self.branch = branch
        self.semester = semester
        self.mark = mark
    def total_marks(self):
        return sum(self.mark.values())
    def percentage(self):
        total = self.total_marks()
        return (total / 600) * 100  
    def grade(self):
        percentage = self.percentage()
        if percentage >= 90:
            return "topper"
        elif percentage >= 80:
            return "best"
        elif percentage >= 70:
            return "good"
        elif percentage >= 60:
            return "average"
        else:
            return "fail"
    def passed(self):
        for mark in self.mark.values():
            if mark < 35:
                return False
            
            return True
    def dict(self):
        return {
            "name": self.name,
            "roll_no": self.roll_no,
            "branch": self.branch,
            "semester": self.semester,
            "mark": self.mark,
            "total_marks": self.total_marks(),
            "percentage": self.percentage(),
            "grade": self.grade(),
            "passed": self.passed()
        }
    def store(self):
        try:
            with open("student.json", "r") as f:
                data = json.load(f)

            return data
        except FileNotFoundError:
            return []
    def save(self, data):
        with open("student.json", "w") as f:
            json.dump(data, f, indent=4)
    def getthemark(self, subject):
        try:
            marks  = int(input(f"Enter the marks for {subject}: "))
            if marks < 0 or marks > 100:
                print(" Please enter a value between 0 and 100.")
                return self.getthemark(subject)
            return marks
        except ValueError:      
            print(" Please enter a valid number.")
            return self.getthemark(subject)
    def add_student(self):
        name = input("Enter the name of the student: ").strip()
        roll_no = input("Enter the roll number of the student: ").strip()
        if not name or not roll_no:
            print(" please give a name and roll number for the student.")

            return self.add_student()
            if any(student.name == name and student.roll_no == roll_no for student in self.store()):
                print("  name and roll number already exists.")
                return self.add_student()
        branch = input("Enter the branch of the student: ").strip()
        if not branch:
            print(" please give the branch of the  student.")
            return self.add_student()
        semester = input("Enter the semester of the student: ").strip()
        if not semester:
            print(" please give the semester of the student.")
            return self.add_student()
        mark = {}
        for subject in subjects:
            mark[subject] = self.getthemark(subject)
        student = Student(name, roll_no, branch, semester, mark)
        data = self.store()
        data.append(student.dict())
        self.save(data)
        print(f"student {name} added successfully.")
    def show_mark(student):
        print(f"Name: {student['name']}")
        print(f"Roll Number: {student['roll_no']}")
        print(f"Branch: {student['branch']}")
        print(f"Semester: {student['semester']}")
        print("Marks:")

        for subject, mark in student['mark'].items():
            print(f"{subject}: {mark}")

        print(f"Total Marks: {student['total_marks']}")
        print(f"Percentage: {student['percentage']:.2f}%")
        print(f"Grade: {student['grade']}")

        if student['passed']:
            print("Result: Passed")
        else:
            print("Result: Failed")
    def show_all_students(self):
            data = self.store()
            if not data:
                print("No students found.")
                return
            for student in data:
                Student.show_mark(student)
                print("-" * 20)
    def search_student(self):
        roll_no = input("enter the roll number  to search: ").strip()
        data = self.store()
        for student in data:
            if student["roll_no"] == roll_no:
                Student.show_mark(student)
                return print(f"no student found with roll number {roll_no}.")
        
    def delete_student(self):   
                roll_no = input("enter the roll number of the student to delete: ").strip()
                data = self.store()
                for i, student in enumerate(data):
                    if student["roll_no"] == roll_no:
                        del data[i]
                        self.save(data)
                        print(f"student with roll number {roll_no} deleted successfully.")
                    return print(f"No student found with roll number {roll_no}.")
            
    def about_student(students):
        if not students:
            print("No students found.")
            return
            highest_mark = max(students, key=lambda student: student["total_marks"])
            lowest_mark = min(students, key=lambda student: student["total_marks"])
            average = sum(student["total_marks"] for student in students) / len(students)
            passed_students = [student for student in students if student["passed"]]
            failed_students = [student for student in students if not student["passed"]]
            print(f"Highest Mark: {highest_mark['name']} ({highest_mark['total_marks']})")
            print(f"Lowest Mark: {lowest_mark['name']} ({lowest_mark['total_marks']})")
            print(f"Average Mark: {average:.2f}")
            print(f"Passed Students: {len(passed_students)}")
            print(f"Failed Students: {len(failed_students)}")
    def main():
        student = Student("", "", "", "", {})
        while True:
            print("\n--- MITRA MANAGEMENT SYSTEM ---")
            print("1. Add Student")
            print("2. Show All Students")
            print("3. Search Student")
            print("4. Delete Student")
            print("5. About Students")
            print("6. Exit")
            choice = input("Enter your choice: ").strip()
            if choice == "1":
                student.add_student()
            elif choice == "2":
                student.show_all_students()
            elif choice == "3":
                student.search_student()
            elif choice == "4":
                student.delete_student()
            elif choice == "5":
                data = student.store()
                Student.about_student(data)
            elif choice == "6":
                print("Exiting the program.")
                break
            else:
                print("Invalid choice. Please try again.")
if __name__ == "__main__":
    Student.main()
