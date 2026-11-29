"""
Student Management System
Demonstrates Python OOP concepts:
Class & Object, Attributes, Methods, Inheritance, Polymorphism,
Method Overriding, Method Overloading, and Encapsulation.
"""


class Student:
    """Base class for all students."""

    university = "Ostad University"  # class attribute shared by all students

    def __init__(self, name, student_id, email, age, department):
        self.name = name
        self.student_id = student_id
        self.__email = email          # private attribute (encapsulation)
        self.age = age
        self.department = department
        self.__marks = {}             # private attribute: subject -> mark

    # ---------- Encapsulation: getters / setters ----------
    def get_email(self):
        return self.__email

    def set_email(self, new_email):
        if "@" in new_email and "." in new_email:
            self.__email = new_email
        else:
            print(f"Invalid email: {new_email}")

    def get_marks(self):
        return dict(self.__marks)  # return a copy so outside code can't modify the original

    # ---------- Method Overloading (*args / **kwargs) ----------
    def add_marks(self, *args, **kwargs):
        """
        Add marks in different ways:
            add_marks("Math", 85)                     -> one subject
            add_marks(("Math", 85), ("Physics", 78))  -> many subjects as tuples
            add_marks(Math=85, Physics=78)            -> keyword arguments
        """
        if len(args) == 2 and isinstance(args[0], str):
            self.__set_mark(args[0], args[1])
        else:
            for subject, mark in args:
                self.__set_mark(subject, mark)
        for subject, mark in kwargs.items():
            self.__set_mark(subject, mark)

    def __set_mark(self, subject, mark):  # private helper method
        if 0 <= mark <= 100:
            self.__marks[subject] = mark
        else:
            print(f"Invalid mark {mark} for {subject}. Must be 0-100.")

    # ---------- Core methods ----------
    def get_student_type(self):
        return "General Student"

    def average_marks(self):
        if not self.__marks:
            return 0
        return sum(self.__marks.values()) / len(self.__marks)

    def calculate_result(self):
        """Return (average, grade) based on a standard grading scale."""
        avg = self.average_marks()
        if avg >= 80:
            grade = "A+"
        elif avg >= 70:
            grade = "A"
        elif avg >= 60:
            grade = "B"
        elif avg >= 50:
            grade = "C"
        elif avg >= 40:
            grade = "D"
        else:
            grade = "F"
        return avg, grade

    def display_info(self, show_marks=False):
        """Default argument also shows method overloading."""
        avg, grade = self.calculate_result()
        print("-" * 45)
        print(f"Type       : {self.get_student_type()}")
        print(f"Name       : {self.name}")
        print(f"ID         : {self.student_id}")
        print(f"Email      : {self.__email}")
        print(f"Age        : {self.age}")
        print(f"Department : {self.department}")
        print(f"University : {Student.university}")
        self._display_extra_info()
        if show_marks:
            for subject, mark in self.__marks.items():
                print(f"   {subject:<12}: {mark}")
        print(f"Average    : {avg:.2f}")
        print(f"Grade      : {grade}")

    def _display_extra_info(self):
        """Hook for child classes to print their own attributes."""
        pass


class UndergraduateStudent(Student):
    """Undergraduate student with semester and credit info."""

    def __init__(self, name, student_id, email, age, department, semester, credits_completed=0):
        super().__init__(name, student_id, email, age, department)
        self.semester = semester
        self.credits_completed = credits_completed

    # Method Overriding
    def get_student_type(self):
        return "Undergraduate Student"

    def _display_extra_info(self):
        print(f"Semester   : {self.semester}")
        print(f"Credits    : {self.credits_completed}")


class GraduateStudent(Student):
    """Graduate student with research topic and supervisor."""

    def __init__(self, name, student_id, email, age, department, research_topic, supervisor="Not assigned"):
        super().__init__(name, student_id, email, age, department)
        self.research_topic = research_topic
        self.supervisor = supervisor

    # Method Overriding
    def get_student_type(self):
        return "Graduate Student"

    # Method Overriding: graduate students use a stricter grading scale
    def calculate_result(self):
        avg = self.average_marks()
        if avg >= 85:
            grade = "A+"
        elif avg >= 75:
            grade = "A"
        elif avg >= 65:
            grade = "B"
        elif avg >= 55:
            grade = "C"
        else:
            grade = "F"
        return avg, grade

    def _display_extra_info(self):
        print(f"Research   : {self.research_topic}")
        print(f"Supervisor : {self.supervisor}")


def main():
    # ---------- Class & Object ----------
    s1 = Student("Rahim Uddin", "S-101", "rahim@example.com", 20, "CSE")
    s2 = UndergraduateStudent("Karim Ahmed", "U-201", "karim@example.com", 21, "EEE", semester=5, credits_completed=90)
    s3 = GraduateStudent("Nusrat Jahan", "G-301", "nusrat@example.com", 25, "CSE",
                         research_topic="Machine Learning in Healthcare", supervisor="Dr. Hasan")

    # ---------- Method Overloading: same method, different argument styles ----------
    s1.add_marks("Math", 72)                                   # one subject
    s2.add_marks(("Circuits", 88), ("Math", 79), ("Physics", 81))  # many tuples
    s3.add_marks(AI=82, Statistics=76, Research=90)             # keyword arguments
    s3.add_marks("Thesis", 150)                                 # invalid mark -> rejected

    # ---------- Polymorphism: same method call, different behavior ----------
    print("\n=== Polymorphism: get_student_type() ===")
    students = [s1, s2, s3]
    for student in students:
        print(f"{student.name:<15} -> {student.get_student_type()}")

    print("\n=== Polymorphism: display_info() ===")
    for student in students:
        student.display_info(show_marks=True)

    # Same average, different grade because GraduateStudent overrides calculate_result()
    print("\n=== Method Overriding: calculate_result() with same marks ===")
    u = UndergraduateStudent("Test UG", "U-999", "ug@example.com", 20, "CSE", semester=1)
    g = GraduateStudent("Test G", "G-999", "g@example.com", 24, "CSE", research_topic="Test")
    u.add_marks(Math=82)
    g.add_marks(Math=82)
    print(f"Undergraduate with 82 -> {u.calculate_result()[1]}")
    print(f"Graduate      with 82 -> {g.calculate_result()[1]}")

    # ---------- Encapsulation ----------
    print("\n=== Encapsulation ===")
    print("Email via getter:", s1.get_email())
    s1.set_email("rahim.new@example.com")
    print("Updated email   :", s1.get_email())
    s1.set_email("wrong-email")  # rejected by setter
    try:
        print(s1.__email)
    except AttributeError:
        print("Direct access to s1.__email failed -> attribute is private")

    # ---------- Inheritance check ----------
    print("\n=== Inheritance ===")
    print("UndergraduateStudent is a Student:", issubclass(UndergraduateStudent, Student))
    print("GraduateStudent is a Student     :", issubclass(GraduateStudent, Student))
    print("s3 is instance of Student        :", isinstance(s3, Student))


if __name__ == "__main__":
    main()
