class Student:
    def __init__(self, student_id, first_name, last_name, group):
        self.student_id = student_id
        self.first_name = first_name
        self.last_name = last_name
        self.group = group
        self.grades = {}  # предмет: список оценок

    def full_name(self):
        return f"{self.last_name} {self.first_name}"

    def add_grade(self, subject, grade):
        self.grades.setdefault(subject, []).append(grade)

    def average(self):
        all_grades = [g for marks in self.grades.values() for g in marks]
        if not all_grades:
            return 0.0
        return sum(all_grades) / len(all_grades)

    def average_by_subject(self, subject):
        marks = self.grades.get(subject, [])
        if not marks:
            return 0.0
        return sum(marks) / len(marks)

    def to_dict(self):
        return {
            "id": self.student_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "group": self.group,
            "grades": self.grades,
        }

    @classmethod
    def from_dict(cls, data):
        student = cls(data["id"], data["first_name"],
                      data["last_name"], data["group"])
        student.grades = data.get("grades", {})
        return student

    def __str__(self):
        if not self.grades:
            marks = "оценок нет"
        else:
            marks = "; ".join(
                f"{subj}: {', '.join(map(str, lst))}"
                for subj, lst in self.grades.items()
            )
        return (f"[№{self.student_id}] {self.full_name()}, "
                f"группа {self.group} — {marks}")


class GradeBook:
    def __init__(self):
        self.students = []
        self.next_id = 1

    def add_student(self, first_name, last_name, group):
        student = Student(self.next_id, first_name, last_name, group)
        self.next_id += 1
        self.students.append(student)
        return student

    def find_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None

    def to_list(self):
        return [student.to_dict() for student in self.students]

    @classmethod
    def from_list(cls, data):
        book = cls()
        for item in data:
            book.students.append(Student.from_dict(item))
        if book.students:
            book.next_id = max(s.student_id for s in book.students) + 1
        return book
