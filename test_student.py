import unittest
from main import Student, Course


class TestStudent(unittest.TestCase):

    def setUp(self):
        self.student = Student("Anshuman", 101)

    # Test 1: Student Name
    def test_student_name(self):
        self.assertEqual(self.student.name, "Anshuman")

    # Test 2: Student ID
    def test_student_id(self):
        self.assertEqual(self.student.student_id, 101)

    # Test 3: Add Marks
    def test_add_marks(self):
        self.student.add_marks(90)
        self.assertEqual(self.student.marks, [90])

    # Test 4: Calculate Average
    def test_average(self):
        self.student.add_marks(80)
        self.student.add_marks(90)
        self.assertEqual(self.student.calculate_average(), 85)

    # Test 5: Calculate Grade
    def test_grade(self):
        self.student.add_marks(95)
        self.assertEqual(self.student.calculate_grade(), "A")


if __name__ == "__main__":
    unittest.main()