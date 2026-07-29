import numpy as np


class Person:
    total_people = 0

    def __init__(self, name, national_id, age):
        self.name = name
        self.national_id = national_id
        self.age = age
        Person.total_people += 1

    @staticmethod
    def is_valid_national_id(national_id):
        return national_id.isdigit() and len(national_id) == 10

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")
        self._age = value

    def __str__(self):
        return f"{self.name} (National ID: {self.national_id}, Age: {self.age})"

    def __repr__(self):
        return f"Person(name={self.name!r}, national_id={self.national_id!r}, age={self.age})"

    def __eq__(self, other):
        if not isinstance(other, Person):
            return NotImplemented
        return self.national_id == other.national_id

    def __hash__(self):
        return hash(self.national_id)


class Course:
    total_courses = 0

    def __init__(self, name, code, units):
        self.name = name
        self.code = code
        self.units = units
        Course.total_courses += 1

    def __str__(self):
        return f"{self.name} ({self.code}) - {self.units} units"

    def __repr__(self):
        return f"Course(name={self.name!r}, code={self.code!r}, units={self.units})"

    def __eq__(self, other):
        if not isinstance(other, Course):
            return NotImplemented
        return self.code == other.code

    def __hash__(self):
        return hash(self.code)


class Student(Person):
    total_students = 0

    def __init__(self, name, national_id, age, student_id):
        super().__init__(name, national_id, age)
        self.student_id = student_id
        self.courses = {}
        Student.total_students += 1

    def add_grade(self, course, grade):
        if not 0 <= grade <= 20:
            raise ValueError("Grade must be between 0 and 20")
        self.courses[course.code] = (course, grade)

    @property
    def total_units(self):
        return sum(course.units for course, _ in self.courses.values())

    @property
    def gpa(self):
        if not self.courses or self.total_units == 0:
            return 0.0
        weighted_sum = sum(course.units * grade for course, grade in self.courses.values())
        return round(weighted_sum / self.total_units, 2)

    def transcript(self):
        lines = [f"Transcript for {self.name} (Student ID: {self.student_id})"]
        if not self.courses:
            lines.append("  No grades recorded yet.")
        for course, grade in self.courses.values():
            lines.append(f"  {course.name} ({course.units} units): {grade}")
        lines.append(f"Overall GPA: {self.gpa}")
        return "\n".join(lines)

    def __str__(self):
        return f"Student: {self.name} | ID: {self.student_id} | GPA: {self.gpa}"

    def __repr__(self):
        return f"Student(name={self.name!r}, student_id={self.student_id!r}, gpa={self.gpa})"


def merge_sort(items, key=lambda x: x, reverse=False):
    if len(items) <= 1:
        return items[:]
    mid = len(items) // 2
    left = merge_sort(items[:mid], key, reverse)
    right = merge_sort(items[mid:], key, reverse)
    return _merge(left, right, key, reverse)


def _merge(left, right, key, reverse):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        a, b = key(left[i]), key(right[j])
        take_left = (a >= b) if reverse else (a <= b)
        if take_left:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def grade_statistics(students, passing_grade=10):
    all_grades = []
    for student in students:
        for _, grade in student.courses.values():
            all_grades.append(grade)

    if not all_grades:
        return {"count": 0, "mean": None, "max": None, "min": None, "std": None, "passed": 0, "failed": 0}

    grades_array = np.array(all_grades)
    return {
        "count": int(grades_array.size),
        "mean": round(float(np.mean(grades_array)), 2),
        "max": float(np.max(grades_array)),
        "min": float(np.min(grades_array)),
        "std": round(float(np.std(grades_array)), 2),
        "passed": int(np.sum(grades_array >= passing_grade)),
        "failed": int(np.sum(grades_array < passing_grade)),
    }


def gpa_statistics(students):
    gpas = np.array([s.gpa for s in students if s.courses])
    if gpas.size == 0:
        return None
    return {
        "mean_gpa": round(float(np.mean(gpas)), 2),
        "max_gpa": float(np.max(gpas)),
        "min_gpa": float(np.min(gpas)),
        "std_gpa": round(float(np.std(gpas)), 2),
    }


class SystemManager:
    def __init__(self):
        self.students = {}
        self.courses = {}

    def add_student(self, student):
        if student.student_id in self.students:
            raise ValueError("This student is already registered")
        self.students[student.student_id] = student

    def remove_student(self, student_id):
        if student_id not in self.students:
            raise KeyError("No student found with this ID")
        del self.students[student_id]

    def add_course(self, course):
        self.courses[course.code] = course

    def register_grade(self, student_id, course_code, grade):
        student = self.students.get(student_id)
        course = self.courses.get(course_code)
        if not student or not course:
            raise KeyError("Student or course not found")
        student.add_grade(course, grade)

    def print_transcript(self, student_id):
        print(self.students[student_id].transcript())

    def sorted_students_by_gpa(self, reverse=True):
        return merge_sort(list(self.students.values()), key=lambda s: s.gpa, reverse=reverse)

    def sorted_students_by_units(self, reverse=True):
        return merge_sort(list(self.students.values()), key=lambda s: s.total_units, reverse=reverse)

    def sorted_students_by_name(self, reverse=False):
        return merge_sort(list(self.students.values()), key=lambda s: s.name, reverse=reverse)

    def class_grade_report(self):
        return grade_statistics(list(self.students.values()))

    def class_gpa_report(self):
        return gpa_statistics(list(self.students.values()))


def main():
    system = SystemManager()

    math = Course("General Mathematics", "MATH101", 3)
    programming = Course("Advanced Programming", "CS201", 4)
    physics = Course("Physics", "PHYS101", 3)
    for c in (math, programming, physics):
        system.add_course(c)

    s1 = Student("Ali Rezaei", "1234567890", 20, "S1001")
    s2 = Student("Sara Ahmadi", "0987654321", 21, "S1002")
    s3 = Student("Mohammad Karimi", "1122334455", 22, "S1003")
    for s in (s1, s2, s3):
        system.add_student(s)

    system.register_grade("S1001", "MATH101", 18)
    system.register_grade("S1001", "CS201", 19.5)
    system.register_grade("S1002", "MATH101", 14)
    system.register_grade("S1002", "PHYS101", 9)
    system.register_grade("S1003", "CS201", 16)
    system.register_grade("S1003", "PHYS101", 20)

    print("=== Transcripts ===")
    for sid in system.students:
        system.print_transcript(sid)
        print()

    print("=== Sorted by GPA (descending) ===")
    for s in system.sorted_students_by_gpa():
        print(s)

    print("\n=== Sorted by total units (descending) ===")
    for s in system.sorted_students_by_units():
        print(s)

    print("\n=== Sorted by name (ascending) ===")
    for s in system.sorted_students_by_name():
        print(s)

    print("\n=== Class grade statistics ===")
    print(system.class_grade_report())

    print("\n=== Class GPA statistics ===")
    print(system.class_gpa_report())

    print(f"\nTotal people created: {Person.total_people}")
    print(f"Total students created: {Student.total_students}")
    print(f"Total courses created: {Course.total_courses}")


if __name__ == "__main__":
    main()
