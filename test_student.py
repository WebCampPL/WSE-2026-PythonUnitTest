import unittest
from student import Student
class TestStudent(unittest.TestCase):
    def setUp(self):
        self.student = Student(1, "TestFirstName", "TestLastName",1)

    # scenariusz1: dodanie wartości minimalnej jako ocena
    def test_add_grade_minimum(self):
        self.student.add_grade(2.0)
        self.assertIn(2.0, self.student.grades)

    # scenariusz2: dodanie wartości maksymalnej jako ocena
    def test_add_grade_maximum(self):
        self.student.add_grade(5.0)
        self.assertIn(5.0, self.student.grades)

    # scenariusz3: dodanie wartości poniżej  zakresu
    def test_add_grade_below(self):
        self.student.add_grade(1.0)
        self.assertNotIn(1.0, self.student.grades)

    # scenariusz4: dodanie wartości powyżej  zakresu
    def test_add_grade_above(self):
        self.student.add_grade(5.5)
        self.assertNotIn(5.5, self.student.grades)

    # scenariusz5: średnia bez ocen
    def test_avg_no_grades(self):
        result = self.student.get_avg_grade()
        self.assertEqual(result, 0.0)

    # scenariusz6: średnia z jednej oceny
    def test_avg_single_grade(self):
        self.student.add_grade(5.0)
        result = self.student.get_avg_grade()
        self.assertEqual(result, 5.0)

    # scenariusz7: średnia z wielu ocen
    def test_avg_multiple_grades(self):
        self.student.add_grade(3.0)
        self.student.add_grade(4.0)
        result = self.student.get_avg_grade()
        self.assertEqual(result, 3.5)

if __name__ == '__main__':
    unittest.main()
