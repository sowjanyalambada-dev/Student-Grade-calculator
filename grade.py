import csv

students = {}
subjects = ["Python", "Maths", "English", "Physics", "Data Analytics"]


def load_students():
    try:
        with open("student.csv", "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            for row in reader:
                roll = row["Roll No"].strip()

                student = {
                    "name": row["Student Name"].strip(),
                    "attendance": float(row["Attendance"].replace("%", ""))
                }

                for subject in subjects:
                    student[subject] = float(row[subject])

                students[roll] = student

        print(len(students), "students loaded successfully.")

    except FileNotFoundError:
        print("student.csv file not found.")

    except (KeyError, ValueError):
        print("Please check the CSV file columns and values.")


def get_grade(average):
    if average >= 90:
        return "A+"
    elif average >= 80:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 60:
        return "C"
    elif average >= 50:
        return "D"
    elif average >= 40:
        return "E"
    else:
        return "F"


def get_result(student):
    marks = [student[subject] for subject in subjects]

    total = sum(marks)
    average = total / len(subjects)

    passed = all(mark >= 40 for mark in marks) and student["attendance"] >= 75

    return {
        "total": total,
        "average": average,
        "grade": get_grade(average),
        "highest": max(marks),
        "lowest": min(marks),
        "status": "Pass" if passed else "Fail"
    }


def add_student():
    roll = input("Enter roll number: ").strip()

    if not roll or roll in students:
        print("Invalid or existing roll number.")
        return

    name = input("Enter student name: ").strip()

    if not name:
        print("Name cannot be empty.")
        return

    student = {"name": name}

    for subject in subjects:
        while True:
            try:
                mark = float(input("Enter " + subject + " marks: "))

                if 0 <= mark <= 100:
                    student[subject] = mark
                    break

                print("Enter marks between 0 and 100.")

            except ValueError:
                print("Enter a valid number.")

    while True:
        try:
            attendance = float(input("Enter attendance percentage: "))

            if 0 <= attendance <= 100:
                student["attendance"] = attendance
                break

            print("Enter attendance between 0 and 100.")

        except ValueError:
            print("Enter a valid number.")

    students[roll] = student
    print("Student added successfully.")


def display_student_result():
    roll = input("Enter roll number: ").strip()

    if roll not in students:
        print("Student not found.")
        return

    student = students[roll]
    result = get_result(student)

    print("\nStudent Name:", student["name"])
    print("Roll Number:", roll)

    for subject in subjects:
        print(subject + ":", student[subject])

    print("Attendance:", student["attendance"], "%")
    print("Total Marks:", result["total"], "/500")
    print("Average:", round(result["average"], 2))
    print("Highest Mark:", result["highest"])
    print("Lowest Mark:", result["lowest"])
    print("Grade:", result["grade"])
    print("Result:", result["status"])


def display_all_students():
    if not students:
        print("No student records available.")
        return

    print("\nRoll No\tName\tAverage\tGrade\tResult")

    for roll, student in students.items():
        result = get_result(student)

        print(
            roll,
            student["name"],
            round(result["average"], 2),
            result["grade"],
            result["status"],
            sep="\t"
        )


def class_performance_analysis():
    if not students:
        print("No student records available.")
        return

    results = [get_result(student) for student in students.values()]

    averages = [result["average"] for result in results]

    passed = sum(result["status"] == "Pass" for result in results)

    print("Total Students:", len(students))
    print("Class Average:", round(sum(averages) / len(averages), 2))
    print("Highest Average:", max(averages))
    print("Lowest Average:", min(averages))
    print("Passed Students:", passed)
    print("Failed Students:", len(students) - passed)
    print("Pass Percentage:", round(passed / len(students) * 100, 2), "%")


def find_class_topper():
    if not students:
        print("No student records available.")
        return

    roll, student = max(
        students.items(),
        key=lambda item: get_result(item[1])["average"]
    )

    result = get_result(student)

    print("Class Topper:", student["name"])
    print("Roll Number:", roll)
    print("Average:", round(result["average"], 2))
    print("Grade:", result["grade"])


def delete_student():
    roll = input("Enter roll number: ").strip()

    if roll in students:
        del students[roll]
        print("Student deleted successfully.")
    else:
        print("Student not found.")


def update_student_marks():
    roll = input("Enter roll number: ").strip()

    if roll not in students:
        print("Student not found.")
        return

    for subject in subjects:
        while True:
            try:
                mark = float(input("Enter new " + subject + " marks: "))

                if 0 <= mark <= 100:
                    students[roll][subject] = mark
                    break

                print("Enter marks between 0 and 100.")

            except ValueError:
                print("Enter a valid number.")

    print("Marks updated successfully.")


def student_ranking():
    if not students:
        print("No student records available.")
        return

    ranked = sorted(
        students.items(),
        key=lambda item: get_result(item[1])["average"],
        reverse=True
    )

    for position, (roll, student) in enumerate(ranked, start=1):
        result = get_result(student)

        print(
            position,
            student["name"],
            "(" + roll + ")",
            round(result["average"], 2)
        )


def subject_wise_analysis():
    if not students:
        print("No student records available.")
        return

    for subject in subjects:
        marks = [student[subject] for student in students.values()]

        print("\nSubject:", subject)
        print("Average:", round(sum(marks) / len(marks), 2))
        print("Highest:", max(marks))
        print("Lowest:", min(marks))


def scholarship_eligibility():
    found = False

    for roll, student in students.items():
        result = get_result(student)

        if result["average"] >= 85 and student["attendance"] >= 90 and result["status"] == "Pass":
            print(student["name"], "-", roll, "- Eligible")
            found = True

    if not found:
        print("No students are eligible.")


def re_examination_management():
    found = False

    for roll, student in students.items():
        failed_subjects = [
            subject for subject in subjects
            if student[subject] < 40
        ]

        if failed_subjects:
            print(student["name"], "-", ", ".join(failed_subjects))
            found = True

    if not found:
        print("No students require re-examination.")


def compare_two_students():
    first = input("Enter first roll number: ").strip()
    second = input("Enter second roll number: ").strip()

    if first not in students or second not in students:
        print("Student not found.")
        return

    for roll in [first, second]:
        student = students[roll]
        result = get_result(student)

        print("\nName:", student["name"])
        print("Average:", round(result["average"], 2))
        print("Grade:", result["grade"])
        print("Result:", result["status"])


def attendance_management():
    if not students:
        print("No student records available.")
        return

    for roll, student in students.items():
        print(student["name"], "-", student["attendance"], "%")

    roll = input("Enter roll number to update attendance: ").strip()

    if roll not in students:
        print("Student not found.")
        return

    while True:
        try:
            attendance = float(input("Enter new attendance: "))

            if 0 <= attendance <= 100:
                students[roll]["attendance"] = attendance
                print("Attendance updated successfully.")
                break

            print("Enter a value between 0 and 100.")

        except ValueError:
            print("Enter a valid number.")


def export_results():
    if not students:
        print("No student records available.")
        return

    with open("student_results.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Roll No", "Student Name", "Attendance",
            *subjects, "Total", "Average", "Grade", "Result"
        ])

        for roll, student in students.items():
            result = get_result(student)

            writer.writerow([
                roll,
                student["name"],
                student["attendance"],
                *[student[subject] for subject in subjects],
                result["total"],
                round(result["average"], 2),
                result["grade"],
                result["status"]
            ])

    print("Results exported successfully.")


def search_student():
    roll = input("Enter roll number: ").strip()

    if roll in students:
        student = students[roll]
        result = get_result(student)

        print("Name:", student["name"])
        print("Average:", round(result["average"], 2))
        print("Result:", result["status"])
    else:
        print("Student not found.")


def grade_distribution():
    if not students:
        print("No student records available.")
        return

    grades = {}

    for student in students.values():
        grade = get_result(student)["grade"]
        grades[grade] = grades.get(grade, 0) + 1

    for grade in ["A+", "A", "B", "C", "D", "E", "F"]:
        print(grade, ":", grades.get(grade, 0))


def pass_percentage():
    if not students:
        print("No student records available.")
        return

    passed = sum(
        get_result(student)["status"] == "Pass"
        for student in students.values()
    )

    print("Pass Percentage:", round(passed / len(students) * 100, 2), "%")


def attendance_shortage_report():
    found = False

    for roll, student in students.items():
        if student["attendance"] < 75:
            print(student["name"], "-", student["attendance"], "%")
            found = True

    if not found:
        print("No attendance shortage found.")


def generate_student_report():
    roll = input("Enter roll number: ").strip()

    if roll not in students:
        print("Student not found.")
        return

    student = students[roll]
    result = get_result(student)

    print("\nSTUDENT REPORT")
    print("Name:", student["name"])
    print("Roll Number:", roll)

    for subject in subjects:
        print(subject + ":", student[subject])

    print("Attendance:", student["attendance"], "%")
    print("Total:", result["total"], "/500")
    print("Average:", round(result["average"], 2))
    print("Grade:", result["grade"])
    print("Result:", result["status"])


def show_menu():
    print("\nSTUDENT GRADE CALCULATOR")
    print("1. Add Student")
    print("2. Display Student Result")
    print("3. Display All Students")
    print("4. Class Performance Analysis")
    print("5. Find Class Topper")
    print("6. Delete Student")
    print("7. Update Student Marks")
    print("8. Student Ranking")
    print("9. Subject-Wise Analysis")
    print("10. Scholarship Eligibility")
    print("11. Re-Examination Management")
    print("12. Compare Two Students")
    print("13. Attendance Management")
    print("14. Export Results to CSV")
    print("15. Search Student")
    print("16. Grade Distribution")
    print("17. Pass Percentage")
    print("18. Attendance Shortage Report")
    print("19. Generate Student Report")
    print("20. Exit")


def main():
    load_students()

    actions = {
        1: add_student,
        2: display_student_result,
        3: display_all_students,
        4: class_performance_analysis,
        5: find_class_topper,
        6: delete_student,
        7: update_student_marks,
        8: student_ranking,
        9: subject_wise_analysis,
        10: scholarship_eligibility,
        11: re_examination_management,
        12: compare_two_students,
        13: attendance_management,
        14: export_results,
        15: search_student,
        16: grade_distribution,
        17: pass_percentage,
        18: attendance_shortage_report,
        19: generate_student_report
    }

    while True:
        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "20":
            print("Thank you for using Student Grade Calculator.")
            break

        if choice.isdigit() and int(choice) in actions:
            actions[int(choice)]()
        else:
            print("Please enter a valid option.")


if __name__ == "__main__":
    main()