import copy


class AgeDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if value is None or (isinstance(value, str) and not value.strip()):
            raise ValueError("Поле 'age' не повинно бути пустим.")
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Поле 'age' повинно бути цілим числом.")
        if not 16 < value <= 70:
            raise ValueError("Значення поля 'age' повинно бути в діапазоні від 17 до 70.")
        setattr(instance, self.private_name, value)


class EmailDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise TypeError("Поле 'email' повинно бути рядком.")
        if len(value.strip()) == 0:
            raise ValueError("Поле 'email' не повинно бути пустим.")
        if value.count("@") != 1:
            raise ValueError("Електронна адреса обов'язково повинна містити 1 символ @.")
        setattr(instance, self.private_name, value.strip())


class AverageGradeDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if value is None or (isinstance(value, str) and not value.strip()):
            raise ValueError("Поле 'average_grade' не повинно бути пустим.")
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Поле 'average_grade' повинно бути числом.")
        if not 0 < value <= 12:
            raise ValueError("Значення поля 'average_grade' повинно бути в діапазоні від 1 до 12.")
        setattr(instance, self.private_name, value)


class HourlyRateDescriptor:
    def __set_name__(self, owner, name):
        self.private_name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.private_name)

    def __set__(self, instance, value):
        if value is None or (isinstance(value, str) and not value.strip()):
            raise ValueError("Поле 'hourly_rate' не повинно бути пустим.")
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Поле 'hourly_rate' повинно бути числом.")
        if value <= 0:
            raise ValueError("Погодинна ставка повинна бути більше нуля.")
        setattr(instance, self.private_name, value)


class Person:
    age = AgeDescriptor()
    email = EmailDescriptor()

    def __init__(self, name, second_name, age, email):

        if not isinstance(name, str):
            raise TypeError("Поле 'Name' повинно бути рядком.")
        if len(name.strip()) == 0:
            raise ValueError("Поле 'name' не повинно бути пустим.")
        self.name = name.strip()

        if not isinstance(second_name, str):
            raise TypeError("Поле 'Second name' повинно бути рядком.")
        if len(second_name.strip()) == 0:
            raise ValueError("Поле 'second_name' не повинно бути пустим.")
        self.second_name = second_name.strip()

        self.email = email
        self.age = age

    def __str__(self):
        return f"{self.name} {self.second_name}, {self.age} років, адреса електронної пошти: {self.email}."


class Student(Person):
    average_grade = AverageGradeDescriptor()

    def __init__(self, name, second_name, age, email, group_number,
                 courses, average_grade):
        super().__init__(name, second_name, age, email)

        if group_number is None or (isinstance(group_number, str) and not group_number.strip()):
            raise ValueError("Поле 'group_number' не повинно бути пустим.")
        if not isinstance(group_number, (str, int)) or isinstance(group_number, bool):
            raise TypeError("Поле 'group_number' повинно бути рядком або цілим числом.")
        self.group_number = group_number.strip() if isinstance(group_number, str) else str(group_number)

        if not isinstance(courses, list):
            raise TypeError("Поле 'courses' повинно бути списком.")
        for course in courses:
            if not isinstance(course, str):
                raise TypeError("Поле 'course' повинно бути рядком.")
            if len(course.strip()) == 0:
                raise ValueError("Поле 'course' не повинно бути пустим.")
        self.courses = [course.strip() for course in courses]

        self.average_grade = average_grade

    def __str__(self):
        return (f"{self.name} {self.second_name}, {self.age} років, адреса електронної пошти: {self.email},"
                f" група: {self.group_number}, курси: {self.courses}, середній бал {self.average_grade}.")

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade == other.average_grade

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade < other.average_grade

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade <= other.average_grade

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade > other.average_grade

    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade >= other.average_grade


class Teacher(Person):
    hourly_rate = HourlyRateDescriptor()

    def __init__(self, name, second_name, age, email,
                 specialization, experience, hourly_rate):
        super().__init__(name, second_name, age, email)

        if specialization is None or (isinstance(specialization, str) and not specialization.strip()):
            raise ValueError("Поле 'specialization' не повинно бути пустим.")
        if not isinstance(specialization, str):
            raise TypeError("Поле 'specialization' повинно бути рядком.")
        self.specialization = specialization.strip()

        if experience is None or (isinstance(experience, str) and not experience.strip()):
            raise ValueError("Поле 'experience' не повинно бути пустим.")
        if not isinstance(experience, (int, float)) or isinstance(experience, bool):
            raise TypeError("Поле 'experience' повинно бути числом.")
        if experience > self.age - 16:
            raise ValueError("Досвід роботи не може перевищувати вік мінус 16 років.")
        if experience < 0:
            raise ValueError("Досвід не може бути від'ємним.")
        self.experience = experience

        self.hourly_rate = hourly_rate

    def __str__(self):
        return (f"{super().__str__()}, спеціалізація: {self.specialization}, досвід: {self.experience} років, "
                    f"погодинна ставка: {self.hourly_rate}.")

    def __eq__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience == other.experience

    def __lt__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience < other.experience

    def __le__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience <= other.experience

    def __gt__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience > other.experience

    def __ge__(self, other):
        if not isinstance(other, Teacher):
            return NotImplemented
        return self.experience >= other.experience


class Administrator(Person):
    def __init__(self, name, second_name, age, email, position, access_level):
        super().__init__(name, second_name, age, email)

        if position is None or (isinstance(position, str) and not position.strip()):
            raise ValueError("Поле 'position' не повинно бути пустим.")
        if not isinstance(position, str):
            raise TypeError("Поле 'position' повинно бути рядком.")
        self.position = position.strip()

        if access_level is None or (isinstance(access_level, str) and not access_level.strip()):
            raise ValueError("Поле 'access_level' не повинно бути пустим.")
        if not isinstance(access_level, str):
            raise TypeError("Поле 'access_level' повинно бути рядком.")
        self.access_level = access_level.strip()

    def __str__(self):
        return f"{super().__str__()}, посада: {self.position}, рівень доступу: {self.access_level}."


class CourseTemplate:
    def __init__(self, title, hours, topics):

        if title is None or (isinstance(title, str) and not title.strip()):
            raise ValueError("Поле 'title' не повинно бути пустим.")
        if not isinstance(title, str):
            raise TypeError("Поле 'title' повинно бути рядком.")
        self.title = title.strip()

        if hours is None or (isinstance(hours, str) and not hours.strip()):
            raise ValueError("Поле 'hours' не повинно бути пустим.")
        if not isinstance(hours, (int, float)) or isinstance(hours, bool):
            raise TypeError("Поле 'hours' повинно бути числом.")
        if hours <= 0:
            raise ValueError("Значення поля 'hours' повинно бути більше нуля.")
        self.hours = hours

        if not isinstance(topics, list):
            raise TypeError("Поле 'topics' повинно бути списком.")
        for topic in topics:
            if not isinstance(topic, str):
                raise TypeError("Поле 'topics' повинно бути рядком.")
            if len(topic.strip()) == 0:
                raise ValueError("Поле 'topics' не повинно бути пустим.")
        self.topics = [topic.strip() for topic in topics]

    def __str__(self):
        return f"Курс {self.title}, теми: {self.topics}, {self.hours} годин."

    def clone(self):
        return copy.deepcopy(self)


class StudyGroup:
    def __init__(self, group_number , curator , students):

        if group_number is None or (isinstance(group_number, str) and not group_number.strip()):
            raise ValueError("Поле 'group_number' не повинно бути пустим.")
        if not isinstance(group_number, (str, int)) or isinstance(group_number, bool):
            raise TypeError("Поле 'group_number' повинно бути рядком або цілим числом.")
        self.group_number = group_number.strip() if isinstance(group_number, str) else str(group_number)

        if not isinstance(curator, Teacher):
            raise TypeError("Поле 'curator' повинно бути об'єктом класу 'Teacher'.")
        self.curator = curator

        if not isinstance(students, list):
            raise TypeError("Поле 'students' повинно бути списком.")
        for student in students:
            if not isinstance(student, Student):
                raise TypeError("Поле 'students' повинно бути об'єктом класу 'Student'.")
        self.students = list(students)

    def __str__(self):
        students_names = ", ".join(f"{s.name} {s.second_name}" for s in self.students)
        return f"Група номер {self.group_number} у складі: {students_names}, куратор {self.curator}."

    def clone(self):
        return copy.deepcopy(self)

class Curriculum:
    def __init__(self, title, year, courses):

        if title is None or (isinstance(title, str) and not title.strip()):
            raise ValueError("Поле 'title' не повинно бути пустим.")
        if not isinstance(title, str):
            raise TypeError("Поле 'title' повинно бути рядком.")
        self.title = title.strip()

        if year is None or (isinstance(year, str) and not year.strip()):
            raise ValueError("Поле 'year' не повинно бути пустим.")
        if not isinstance(year, int) or isinstance(year, bool):
            raise TypeError("Поле 'year' повинно бути числом.")
        if not 2000 <= year <= 2100:
            raise ValueError("Значення поля 'year' повинно бути в діапазоні від 2000 до 2100.")
        self.year = year

        if not isinstance(courses, list):
            raise TypeError("Поле 'courses' повинно бути списком.")
        for course in courses:
            if not isinstance(course, CourseTemplate):
                raise TypeError("Поле 'courses' повинно бути об'єктом класу 'CourseTemplate'.")
        self.courses = list(courses)

    def __str__(self):
        courses_titles = ", ".join(c.title for c in self.courses)
        return f"Навчальний план '{self.title}' ({self.year} рік), курси: {courses_titles}."

    def clone(self):
        return copy.deepcopy(self)


if __name__ == "__main__":
    print("=== 1. Створення валідних об'єктів ===")
    student1 = Student("Іван", "Коваленко", 19, "ivan@gmail.com", "КН-21",
                       ["Python", "Алгоритми"], 10.5)
    student2 = Student("Олена", "Шевченко", 20, "olena@gmail.com", "КН-21",
                       ["Python", "Бази даних"], 11.2)
    teacher1 = Teacher("Петро", "Мельник", 45, "petro@univ.ua", "Програмування",
                       15, 500)
    teacher2 = Teacher("Марія", "Бондаренко", 38, "maria@univ.ua", "Математика",
                       10, 450)
    admin = Administrator("Андрій", "Ткаченко", 34, "admin@univ.ua", "Декан",
                          "Повний")

    print(student1)
    print(student2)
    print(teacher1)
    print(teacher2)
    print(admin)

    print("\n=== 2. Перевірка магічних методів порівняння ===")
    print(f"student1 > student2 (за балом): {student1 > student2}")
    print(f"student1 < student2 (за балом): {student1 < student2}")
    print(f"teacher1 > teacher2 (за досвідом): {teacher1 > teacher2}")
    print(f"teacher1 == teacher2 (за досвідом): {teacher1 == teacher2}")

    print("\n=== 3. Перевірка Prototype (незалежне клонування) ===")
    course1 = CourseTemplate("Python Pro", 60, ["ООП", "Дескриптори"])
    course_clone = course1.clone()
    course_clone.topics.append("Патерни проєктування")
    print("Оригінал курсу:", course1)
    print("Клон курсу:    ", course_clone)

    group1 = StudyGroup("КН-21", teacher1, [student1])
    group_clone = group1.clone()
    group_clone.group_number = "КН-22"
    group_clone.students.append(student2)
    print("Оригінал групи:", group1)
    print("Клон групи:    ", group_clone)

    plan1 = Curriculum("Комп'ютерні науки", 2026, [course1])
    plan_clone = plan1.clone()
    plan_clone.year = 2027
    plan_clone.courses.append(course_clone)
    print("Оригінал плану:", plan1)
    print("Клон плану:    ", plan_clone)

    print("\n=== 4. Тестування валідації та дескрипторів (обробка виключень) ===")
    invalid_tests = [
        ("Невалідний вік (дескриптор)", lambda: setattr(student1, "age", 15)),
        ("Невалідний email (дескриптор)", lambda: setattr(student1, "email", "ivan_gmail.com")),
        ("Невалідний середній бал (дескриптор)", lambda: setattr(student1, "average_grade", 15)),
        ("Невалідна ставка (дескриптор)", lambda: setattr(teacher1, "hourly_rate", -100)),
        ("Порожнє ім'я при створенні", lambda: Person("", "Іванов", 25, "test@gmail.com")),
        ("Досвід більший за вік - 16", lambda: Teacher("Олег", "Сидоренко", 25,
                                                       "oleg@univ.ua", "Фізика", 12, 300)),
        ("Неправильний тип у StudyGroup", lambda: StudyGroup("КН-23", student1, [student2])),
    ]

    for description, test_func in invalid_tests:
        try:
            test_func()
        except (ValueError, TypeError) as e:
            print(f"[ОК] {description} -> {type(e).__name__}: {e}")
