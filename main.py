from models import GradeBook
import storage


def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Ошибка: нужно целое число.")


def get_grade(prompt):
    while True:
        grade = get_int(prompt)
        if 2 <= grade <= 5:
            return grade
        print("Ошибка: оценка должна быть от 2 до 5.")


def ensure_student(book):
    """Возвращает студента, при необходимости создав нового."""
    sid = get_int("Номер студента (№): ")
    student = book.find_student(sid)
    if student:
        return student
    print(f"Студента с №{sid} нет. Создадим нового.")
    first = input("Имя: ").strip()
    last = input("Фамилия: ").strip()
    group = input("Группа: ").strip()
    student = book.add_student(first, last, group)
    print(f"Создан студент с №{student.student_id}.")
    return student


def main():
    book = GradeBook.from_list(storage.load_data())

    while True:
        print("\n1. Добавить оценку")
        print("2. Показать все оценки")
        print("3. Средний балл")
        print("4. Выход")
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            student = ensure_student(book)
            subject = input("Предмет: ").strip()
            if not subject:
                print("Ошибка: предмет не может быть пустым.")
                continue
            grade = get_grade("Оценка (2–5): ")
            student.add_grade(subject, grade)
            storage.save_data(book.to_list())
            print("Оценка сохранена.")

        elif choice == "2":
            if not book.students:
                print("Журнал пуст.")
            else:
                for student in book.students:
                    print("  " + str(student))

        elif choice == "3":
            student = ensure_student(book)
            print(f"Средний балл {student.full_name()}: {student.average():.2f}")
            for subject in student.grades:
                print(f"  {subject}: {student.average_by_subject(subject):.2f}")

        elif choice == "4":
            storage.save_data(book.to_list())
            print("Данные сохранены. До свидания!")
            break

        else:
            print("Неверная команда.")


if __name__ == "__main__":
    main()
