students = [
    {"name": "Ірина", "surname": "Назарова", "age": 19, "grades": [78, 80, 85]},
    {"name": "Ірина", "surname": "Назарова", "age": 19, "grades": [78, 80, 85]},
    {"name": "Ян", "surname": "Оболоник", "age": 19, "grades": [90, 88, 92]},
    {"name": "Костя", "surname": "Прудніков", "age": 20, "grades": [88, 92, 90]}
]

def add_student():
    name = input("Введіть ім'я нового студента: ")
    surname = input("Введіть прізвище: ")
    age = int(input("Введіть вік: "))
    grades = list(map(int, input("Введіть оцінки через пробіл: ").split()))

    students.append({"name": name, "surname": surname, "age": age, "grades": grades})
    print("Студента додано!")

def output():
    for student in students:
        avg_grade = sum(student["grades"]) / len(student["grades"])
        rounded_grade = round(avg_grade) # округляем
        print(f"Ім'я: {student['name']}, Прізвище: {student['surname']}, Вік: {student['age']}, Середній бал: {avg_grade:.2f} == {rounded_grade}")

def student_info():
    name = input("Введіть ім'я для пошуку: ")
    
    for student in students:
        if student["name"].lower() == name.lower():  # нечутливість до регістру
            avg_grade = sum(student["grades"]) / len(student["grades"])
            print(f"Ім'я: {student['name']}")
            print(f"Прізвище: {student['surname']}")
            print(f"Вік: {student['age']}")
            print(f"Середній бал: {avg_grade:.2f}") # два знаки після крапки
            return  # виходимо після знаходження
    
    print("Студента не знайдено.")

output()
student_info()