from student import Student

def main():
    student1 = Student(1, "Jan", "Kowalski", 2000)
    student1.add_grade(8)
    print(student1.to_string())
    student1.add_grade(3.0)
    student1.add_grade(4.5)
    print(student1.to_string())

if __name__ == '__main__':
    main()
