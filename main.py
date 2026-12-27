import json


# Student Class
class Student:

    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.marks = []

    # Add Marks
    def add_marks(self, mark):
        if mark < 0 or mark > 100:
            raise ValueError("Marks must be between 0 and 100")

        self.marks.append(mark)

    # Calculate Average
    def calculate_average(self):
        if len(self.marks) == 0:
            return 0

        return sum(self.marks) / len(self.marks)

    # Calculate Grade
    def calculate_grade(self):
        average = self.calculate_average()

        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"

    # Convert Student Data into Dictionary
    def to_dict(self):
        return {
            "name": self.name,
            "student_id": self.student_id,
            "marks": self.marks
        }


# Course Class
class Course:

    def __init__(self, course_name):
        self.course_name = course_name
        self.students = []

    # Add Student
    def add_student(self, student):
        self.students.append(student)

    # Save Course and Student Data
    def save_data(self, filename="data.json"):
        data = {
            "course_name": self.course_name,
            "students": [student.to_dict() for student in self.students]
        }

        with open(filename, "w") as file:
            json.dump(data, file, indent=4)

        print("Data saved successfully!")

    # Load Course and Student Data
    @classmethod
    def load_data(cls, filename="data.json"):
        with open(filename, "r") as file:
            data = json.load(file)

        course = cls(data["course_name"])

        for item in data["students"]:
            student = Student(item["name"], item["student_id"])

            for mark in item["marks"]:
                student.add_marks(mark)

            course.add_student(student)

        return course


# Create Student
student1 = Student("Anshuman", 101)

# Add Marks
student1.add_marks(90)
student1.add_marks(85)
student1.add_marks(95)

# Create Course
course1 = Course("Python Programming")

# Add Student to Course
course1.add_student(student1)

# Display Student Details
print("Student Name:", student1.name)
print("Student ID:", student1.student_id)
print("Course:", course1.course_name)
print("Marks:", student1.marks)
print("Average:", student1.calculate_average())
print("Grade:", student1.calculate_grade())

# Save Data
course1.save_data()

# Load Data
loaded_course = Course.load_data()

print("\nData Loaded Successfully!")
print("Loaded Course:", loaded_course.course_name)

for student in loaded_course.students:
    print("Student:", student.name)
    print("Student ID:", student.student_id)
    print("Marks:", student.marks)
    print("Average:", student.calculate_average())
    print("Grade:", student.calculate_grade())