
class Student:
    def __init__(self, name, email):
        self.name = name  # string
        self.email = email  # string
        self.grades = []  # list of integers

    def add_grade(self, grade):
        self.grades.append(grade)

    def average_grade(self):
        if self.grades:
            return sum(self.grades) / len(self.grades)
        else:
            return 0  # Return 0 if there are no grades

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")
        
    def grades_tuple(self):
        return tuple(self.grades)

def get_student_by_email(email):
    return student_dict.get(email)

# Create 3 student objects with different names, emails, and initial grades.
student1 = Student("Alice Johnson", "alice.johnson@example.com")
student1.add_grade(85)
student1.add_grade(90)

student2 = Student("Bob Smith", "bob.smith@example.com")
student2.add_grade(78)
student2.add_grade(82)

student3 = Student("Charlie Brown", "charlie.brown@example.com")
student3.add_grade(92)
student3.add_grade(88)

# Add 2 new grades to each student using the add_grade method.
student1.add_grade(95)
student1.add_grade(87)  
student2.add_grade(80)
student2.add_grade(85)
student3.add_grade(90)
student3.add_grade(93)

# Print the information and average grade for each student using display_info.
student1.display_info()
student2.display_info()
student3.display_info() 

student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
}


print(f"Student found: {get_student_by_email("alice.johnson@example.com")}")  # Should print "Alice Johnson"

grades_t = student1.grades_tuple()

try:
    grades_t[0] = 100
except TypeError:
    print("Cannot modify a tuple: tuples are immutable.")


student1.grades.pop()
student2.grades.pop()
student3.grades.pop()
print("After removing the last grade:")
student1.display_info() 
student2.display_info()
student3.display_info()

grades = student1.grades_tuple()
print(f"First and Last grades for {student1.name}: {grades[0]}, {grades[-1]}")
print(f"Total number of grades for {student1.name}: {len(grades)}")
grades = student2.grades_tuple()
print(f"First and Last grades for {student2.name}: {grades[0]}, {grades[-1]}")
print(f"Total number of grades for {student2.name}: {len(grades)}")
grades = student3.grades_tuple()
print(f"First and Last grades for {student3.name}: {grades[0]}, {grades[-1]}")
print(f"Total number of grades for {student3.name}: {len(grades)}")

count_above_90 = 0
for student in [student1, student2, student3]:
    count_above_90 += sum(grade > 90 for grade in student.grades)

print(f"Number of grades above 90 across all students: {count_above_90}")