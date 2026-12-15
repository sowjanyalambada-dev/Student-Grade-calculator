
subjects = ("Python", "Mathematics", "English", "Physics", "Data Analytics")

students = {}


def calculate_grade(marks, attendance):

    total = sum(marks)
    average = total / 5

    if average >= 90:
        grade = "A+"
    elif average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D"
    else:
        grade = "F"

    if all(mark >= 40 for mark in marks) and attendance >= 75:
        result = "PASS"
    else:
        result = "FAIL"

    return total, average, grade, result


def get_performance(average):

    if average >= 80:
        return "Good Performer"
    elif average >= 50:
        return "Average Student"
    else:
        return "Needs Improvement"


def get_study_hours(marks):

    average = sum(marks) / 5

    if average >= 80:
        hours = 1
    elif average >= 60:
        hours = 2
    elif average >= 40:
        hours = 3
    else:
        hours = 4

    weak_subjects = []

    for i in range(len(subjects)):
        if marks[i] < 60:
            weak_subjects.append(subjects[i])

    hours = hours + (0.5 * len(weak_subjects))

    return hours, weak_subjects


def add_student():

    roll_no = input("Enter Roll Number: ").strip()

    if roll_no == "":
        print("Roll number cannot be empty.")
        return

    if roll_no in students:
        print("Roll number already exists!")
        return

    name = input("Enter Student Name: ").strip()

    if name == "":
        print("Student name cannot be empty.")
        return

    while True:
        try:
            attendance = float(input("Enter Attendance Percentage: "))

            if 0 <= attendance <= 100:
                break
            else:
                print("Enter attendance between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

    marks = []

    for subject in subjects:

        while True:
            try:
                mark = int(input("Enter marks in " + subject + ": "))

                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Enter marks between 0 and 100.")

            except ValueError:
                print("Please enter a valid number.")

    students[roll_no] = {
        "name": name,
        "marks": marks,
        "attendance": attendance
    }

    print("Student added successfully!")


def display_student():

    roll_no = input("Enter Roll Number: ").strip()

    if roll_no not in students:
        print("Student not found!")
        return

    student = students[roll_no]
    marks = student["marks"]
    attendance = student["attendance"]

    total, average, grade, result = calculate_grade(marks, attendance)

    hours, weak_subjects = get_study_hours(marks)

    print("\n========== STUDENT RESULT ==========")
    print("Roll Number :", roll_no)
    print("Name        :", student["name"])
    print("Attendance  :", attendance, "%")

    print("\nSubject-wise Marks:")

    for i in range(len(subjects)):
        print(subjects[i], ":", marks[i])

    print("------------------------------------")
    print("Total Marks :", total, "/ 500")
    print("Average     :", round(average, 2))
    print("Highest     :", max(marks))
    print("Lowest      :", min(marks))
    print("Grade       :", grade)
    print("Result      :", result)
    print("Performance :", get_performance(average))

    if weak_subjects:
        print("Subjects to Improve:", ", ".join(weak_subjects))
    else:
        print("Subjects to Improve: None")

    print("Study Hours Required:", hours, "hours daily")
    print("====================================")


def display_all_students():

    if len(students) == 0:
        print("No students added yet.")
        return

    print("\n========== ALL STUDENTS ==========")

    for roll_no, student in students.items():

        marks = student["marks"]
        attendance = student["attendance"]

        total, average, grade, result = calculate_grade(marks, attendance)

        print("----------------------------------")
        print("Roll Number :", roll_no)
        print("Name        :", student["name"])
        print("Average     :", round(average, 2))
        print("Attendance  :", attendance, "%")
        print("Grade       :", grade)
        print("Result      :", result)
        print("Performance :", get_performance(average))

    print("==================================")


def class_performance():

    if len(students) == 0:
        print("No student records available.")
        return

    averages = []
    passed = 0
    failed = 0
    good = 0
    average_students = 0
    poor = 0

    for student in students.values():

        marks = student["marks"]
        attendance = student["attendance"]

        total, average, grade, result = calculate_grade(marks, attendance)

        averages.append(average)

        if result == "PASS":
            passed += 1
        else:
            failed += 1

        category = get_performance(average)

        if category == "Good Performer":
            good += 1
        elif category == "Average Student":
            average_students += 1
        else:
            poor += 1

    total_students = len(students)

    class_average = sum(averages) / total_students
    highest_average = max(averages)
    lowest_average = min(averages)

    pass_percentage = (passed / total_students) * 100

    print("\n======= CLASS PERFORMANCE =======")
    print("Total Students :", total_students)
    print("Class Average  :", round(class_average, 2))
    print("Highest Average:", highest_average)
    print("Lowest Average :", lowest_average)
    print("Passed Students:", passed)
    print("Failed Students:", failed)
    print("Pass Percentage:", round(pass_percentage, 2), "%")

    print("\nStudent Categories")
    print("Good Performers   :", good)
    print("Average Students  :", average_students)
    print("Poor Performers   :", poor)

    print("=================================")


def find_topper():

    if len(students) == 0:
        print("No student records available.")
        return

    topper_roll = ""
    highest_average = -1

    for roll_no, student in students.items():

        marks = student["marks"]
        attendance = student["attendance"]

        total, average, grade, result = calculate_grade(marks, attendance)

        if average > highest_average:
            highest_average = average
            topper_roll = roll_no

    topper = students[topper_roll]

    total, average, grade, result = calculate_grade(
        topper["marks"], topper["attendance"]
    )

    print("\n========== CLASS TOPPER ==========")
    print("Name    :", topper["name"])
    print("Roll No :", topper_roll)
    print("Average :", round(average, 2))
    print("Grade   :", grade)
    print("Result  :", result)
    print("==================================")


def subject_analysis():

    if len(students) == 0:
        print("No student records available.")
        return

    subject_totals = [0] * len(subjects)

    for student in students.values():

        marks = student["marks"]

        for i in range(len(subjects)):
            subject_totals[i] += marks[i]

    subject_averages = []

    print("\n======= SUBJECT PERFORMANCE =======")

    for i in range(len(subjects)):

        average = subject_totals[i] / len(students)
        subject_averages.append(average)

        print(subjects[i], ":", round(average, 2))

    lowest_average = min(subject_averages)

    print("-----------------------------------")
    print("Subjects needing more improvement:")

    for i in range(len(subjects)):
        if subject_averages[i] == lowest_average:
            print(subjects[i], ":", round(subject_averages[i], 2))

    print("===================================")


def student_performance():

    if len(students) == 0:
        print("No student records available.")
        return

    print("\n======= STUDENT PERFORMANCE =======")

    for roll_no, student in students.items():

        marks = student["marks"]
        attendance = student["attendance"]

        total, average, grade, result = calculate_grade(marks, attendance)

        print("-----------------------------------")
        print("Name       :", student["name"])
        print("Roll Number:", roll_no)
        print("Average    :", round(average, 2))
        print("Category   :", get_performance(average))
        print("Result     :", result)

        if average < 50:
            print("Advice: More practice and regular revision are needed.")
        elif average < 80:
            print("Advice: Focus on subjects with low marks.")
        else:
            print("Advice: Keep up the good work!")

    print("===================================")


def study_hours_report():

    if len(students) == 0:
        print("No student records available.")
        return

    print("\n======= STUDY HOURS REPORT =======")

    for roll_no, student in students.items():

        marks = student["marks"]
        hours, weak_subjects = get_study_hours(marks)

        print("---------------------------------")
        print("Name:", student["name"])
        print("Roll Number:", roll_no)
        print("Study Hours:", hours, "hours daily")

        if weak_subjects:
            print("Focus on:", ", ".join(weak_subjects))
        else:
            print("Continue regular practice.")

    print("=================================")


def delete_student():

    roll_no = input("Enter Roll Number to Delete: ").strip()

    if roll_no in students:
        del students[roll_no]
        print("Student record deleted successfully!")
    else:
        print("Student not found!")


def main_menu():

    while True:

        print("\n========================================")
        print("       STUDENT GRADE CALCULATOR")
        print("========================================")
        print("1. Add Student")
        print("2. Display Student Result")
        print("3. Display All Students")
        print("4. Class Performance Analysis")
        print("5. Find Class Topper")
        print("6. Subject Performance Analysis")
        print("7. Student Performance Analysis")
        print("8. Study Hours Report")
        print("9. Delete Student")
        print("10. Exit")
        print("========================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            display_student()

        elif choice == "3":
            display_all_students()

        elif choice == "4":
            class_performance()

        elif choice == "5":
            find_topper()

        elif choice == "6":
            subject_analysis()

        elif choice == "7":
            student_performance()

        elif choice == "8":
            study_hours_report()

        elif choice == "9":
            delete_student()

        elif choice == "10":
            print("Thank you for using Student Grade Calculator!")
            break

        else:
            print("Invalid choice. Please try again.")


main_menu()
