
import csv

subjects = ("Python", "Mathematics", "English", "Physics", "Data Analytics")
students = {}


def calculate_grade(mark):
    if mark >= 90:
        return "A+"
    elif mark >= 80:
        return "A"
    elif mark >= 70:
        return "B"
    elif mark >= 60:
        return "C"
    elif mark >= 50:
        return "D"
    else:
        return "F"


def calculate_total(marks):
    total = 0
    for subject in subjects:
        total = total + marks[subject]
    return total


def calculate_average(marks):
    return calculate_total(marks) / len(subjects)


def check_result(student):
    if student["attendance"] < 75:
        return "FAIL"

    for subject in subjects:
        if student["marks"][subject] < 40:
            return "FAIL"

    return "PASS"


def student_performance(average):
    if average >= 80:
        return "Good Student"
    elif average >= 60:
        return "Average Student"
    else:
        return "Poor Student"


def study_hours(mark):
    if mark >= 80:
        return "1 hour daily"
    elif mark >= 60:
        return "2 hours daily"
    elif mark >= 40:
        return "3 hours daily"
    else:
        return "4 hours daily"


def get_roll_number():
    while True:
        roll = input("Enter roll number: ").strip()

        if roll == "":
            print("Roll number cannot be empty.")
        else:
            return roll


def get_marks(subject):
    while True:
        try:
            mark = float(input("Enter marks in " + subject + " out of 100: "))

            if mark < 0 or mark > 100:
                print("Marks must be between 0 and 100.")
            else:
                return mark

        except ValueError:
            print("Please enter a valid number.")


def get_attendance():
    while True:
        try:
            attendance = float(input("Enter attendance percentage: "))

            if attendance < 0 or attendance > 100:
                print("Attendance must be between 0 and 100.")
            else:
                return attendance

        except ValueError:
            print("Please enter a valid number.")


def add_student():
    print("\n----- Add Student -----")

    roll = get_roll_number()

    if roll in students:
        print("This roll number already exists.")
        return

    name = input("Enter student name: ").strip()

    if name == "":
        print("Student name cannot be empty.")
        return

    marks = {}

    for subject in subjects:
        marks[subject] = get_marks(subject)

    attendance = get_attendance()

    students[roll] = {
        "name": name,
        "marks": marks,
        "attendance": attendance
    }

    print("Student added successfully.")


def display_student():
    print("\n----- Display Student Result -----")

    roll = get_roll_number()

    if roll not in students:
        print("Student not found.")
        return

    student = students[roll]
    marks = student["marks"]

    print("\nRoll Number:", roll)
    print("Student Name:", student["name"])

    print("\nSubject-wise Results")

    for subject in subjects:
        mark = marks[subject]
        grade = calculate_grade(mark)

        print(subject, ":", mark, "| Grade:", grade)

    total = calculate_total(marks)
    average = calculate_average(marks)
    result = check_result(student)

    print("\nTotal Marks:", total, "/ 500")
    print("Average:", round(average, 2), "%")
    print("Attendance:", student["attendance"], "%")
    print("Final Result:", result)
    print("Performance:", student_performance(average))


def display_all_students():
    print("\n----- Display All Students -----")

    if len(students) == 0:
        print("No student records available.")
        return

    print("Roll No\tName\t\tTotal\tAverage\tResult")

    for roll, student in students.items():
        total = calculate_total(student["marks"])
        average = calculate_average(student["marks"])
        result = check_result(student)

        print(
            roll, "\t",
            student["name"], "\t",
            total, "\t",
            round(average, 2), "\t",
            result
        )


def class_performance():
    print("\n----- Class Performance Analysis -----")

    if len(students) == 0:
        print("No student records available.")
        return

    good = 0
    average_students = 0
    poor = 0
    total_average = 0

    for student in students.values():
        average = calculate_average(student["marks"])
        total_average = total_average + average

        performance = student_performance(average)

        if performance == "Good Student":
            good = good + 1
        elif performance == "Average Student":
            average_students = average_students + 1
        else:
            poor = poor + 1

    class_average = total_average / len(students)

    print("Total Students:", len(students))
    print("Class Average:", round(class_average, 2), "%")
    print("Good Students:", good)
    print("Average Students:", average_students)
    print("Poor Students:", poor)


def find_topper():
    print("\n----- Find Class Topper -----")

    if len(students) == 0:
        print("No student records available.")
        return

    topper_roll = None
    highest_average = -1

    for roll, student in students.items():
        average = calculate_average(student["marks"])

        if average > highest_average:
            highest_average = average
            topper_roll = roll

    topper = students[topper_roll]

    print("Topper Name:", topper["name"])
    print("Roll Number:", topper_roll)
    print("Average:", round(highest_average, 2), "%")
    print("Result:", check_result(topper))


def delete_student():
    print("\n----- Delete Student -----")

    roll = get_roll_number()

    if roll in students:
        del students[roll]
        print("Student deleted successfully.")
    else:
        print("Student not found.")


def update_student_marks():
    print("\n----- Update Student Marks -----")

    roll = get_roll_number()

    if roll not in students:
        print("Student not found.")
        return

    print("Student Name:", students[roll]["name"])

    for subject in subjects:
        print("\nCurrent", subject, "Marks:", students[roll]["marks"][subject])

        choice = input("Do you want to update these marks? (yes/no): ").lower()

        if choice == "yes":
            students[roll]["marks"][subject] = get_marks(subject)

    print("Marks updated successfully.")


def student_ranking():
    print("\n----- Student Ranking -----")

    if len(students) == 0:
        print("No student records available.")
        return

    ranking = []

    for roll, student in students.items():
        average = calculate_average(student["marks"])
        ranking.append([roll, student["name"], average])

    for i in range(len(ranking)):
        for j in range(i + 1, len(ranking)):
            if ranking[i][2] < ranking[j][2]:
                temp = ranking[i]
                ranking[i] = ranking[j]
                ranking[j] = temp

    print("\nStudent Rankings")

    position = 1

    for student in ranking:
        print(
            position,
            "Name:", student[1],
            "| Roll:", student[0],
            "| Average:", round(student[2], 2), "%"
        )
        position = position + 1


def subject_analysis():
    print("\n----- Subject-Wise Analysis -----")

    if len(students) == 0:
        print("No student records available.")
        return

    for subject in subjects:
        total = 0
        highest = -1
        lowest = 101

        for student in students.values():
            mark = student["marks"][subject]
            total = total + mark

            if mark > highest:
                highest = mark

            if mark < lowest:
                lowest = mark

        average = total / len(students)

        print("\nSubject:", subject)
        print("Average Marks:", round(average, 2))
        print("Highest Marks:", highest)
        print("Lowest Marks:", lowest)


def scholarship_eligibility():
    print("\n----- Scholarship Eligibility -----")

    if len(students) == 0:
        print("No student records available.")
        return

    found = False

    for roll, student in students.items():
        average = calculate_average(student["marks"])

        if average >= 90 and student["attendance"] >= 75 and check_result(student) == "PASS":
            print(
                "Eligible:",
                student["name"],
                "| Roll Number:",
                roll,
                "| Average:",
                round(average, 2)
            )
            found = True

    if found == False:
        print("No students are eligible for scholarship.")


def re_examination_management():
    print("\n----- Re-Examination Management -----")

    if len(students) == 0:
        print("No student records available.")
        return

    found = False

    for roll, student in students.items():
        failed_subjects = []

        for subject in subjects:
            if student["marks"][subject] < 40:
                failed_subjects.append(subject)

        if len(failed_subjects) > 0:
            found = True
            print("\nStudent Name:", student["name"])
            print("Roll Number:", roll)
            print("Failed Subjects:", ", ".join(failed_subjects))

        elif student["attendance"] < 75:
            found = True
            print("\nStudent Name:", student["name"])
            print("Roll Number:", roll)
            print("Reason: Attendance below 75%")

    if found == False:
        print("No students require re-examination.")


def compare_two_students():
    print("\n----- Compare Two Students -----")

    roll1 = input("Enter first student roll number: ").strip()
    roll2 = input("Enter second student roll number: ").strip()

    if roll1 not in students or roll2 not in students:
        print("One or both students not found.")
        return

    student1 = students[roll1]
    student2 = students[roll2]

    average1 = calculate_average(student1["marks"])
    average2 = calculate_average(student2["marks"])

    print("\nFirst Student:", student1["name"])
    print("Average:", round(average1, 2), "%")

    print("\nSecond Student:", student2["name"])
    print("Average:", round(average2, 2), "%")

    if average1 > average2:
        print(student1["name"], "has higher marks.")
    elif average2 > average1:
        print(student2["name"], "has higher marks.")
    else:
        print("Both students have equal averages.")


def attendance_management():
    print("\n----- Attendance Management -----")

    roll = get_roll_number()

    if roll not in students:
        print("Student not found.")
        return

    print("Student Name:", students[roll]["name"])
    print("Current Attendance:", students[roll]["attendance"], "%")

    choice = input("Do you want to update attendance? (yes/no): ").lower()

    if choice == "yes":
        students[roll]["attendance"] = get_attendance()
        print("Attendance updated successfully.")


def export_results_to_csv():
    print("\n----- Export Results to CSV -----")

    if len(students) == 0:
        print("No student records available.")
        return

    try:
        with open("student_results.csv", "w", newline="") as file:
            writer = csv.writer(file)

            header = ["Roll Number", "Name"]

            for subject in subjects:
                header.append(subject)

            header.extend(["Total", "Average", "Attendance", "Result"])

            writer.writerow(header)

            for roll, student in students.items():
                row = [roll, student["name"]]

                for subject in subjects:
                    row.append(student["marks"][subject])

                total = calculate_total(student["marks"])
                average = calculate_average(student["marks"])
                result = check_result(student)

                row.extend([
                    total,
                    round(average, 2),
                    student["attendance"],
                    result
                ])

                writer.writerow(row)

        print("Results exported successfully.")
        print("File name: student_results.csv")

    except OSError:
        print("Unable to create the CSV file.")


def search_student():
    print("\n----- Search Student -----")

    search_name = input("Enter student name to search: ").strip().lower()

    if search_name == "":
        print("Please enter a student name.")
        return

    found = False

    for roll, student in students.items():
        if search_name in student["name"].lower():
            average = calculate_average(student["marks"])

            print("\nStudent Found")
            print("Name:", student["name"])
            print("Roll Number:", roll)
            print("Average:", round(average, 2), "%")
            print("Result:", check_result(student))

            found = True

    if found == False:
        print("Student not found.")


def grade_distribution():
    print("\n----- Grade Distribution -----")

    if len(students) == 0:
        print("No student records available.")
        return

    grades = {
        "A+": 0,
        "A": 0,
        "B": 0,
        "C": 0,
        "D": 0,
        "F": 0
    }

    for student in students.values():
        average = calculate_average(student["marks"])
        grade = calculate_grade(average)
        grades[grade] = grades[grade] + 1

    for grade, count in grades.items():
        print(grade, ":", count, "students")


def pass_percentage():
    print("\n----- Pass Percentage -----")

    if len(students) == 0:
        print("No student records available.")
        return

    passed = 0
    failed = 0

    for student in students.values():
        if check_result(student) == "PASS":
            passed = passed + 1
        else:
            failed = failed + 1

    total = len(students)
    percentage = (passed / total) * 100

    print("Total Students:", total)
    print("Passed Students:", passed)
    print("Failed Students:", failed)
    print("Pass Percentage:", round(percentage, 2), "%")


def attendance_shortage_report():
    print("\n----- Attendance Shortage Report -----")

    if len(students) == 0:
        print("No student records available.")
        return

    found = False

    for roll, student in students.items():
        if student["attendance"] < 75:
            print("\nName:", student["name"])
            print("Roll Number:", roll)
            print("Attendance:", student["attendance"], "%")
            print("Required Attendance: 75%")

            shortage = 75 - student["attendance"]
            print("Attendance Shortage:", round(shortage, 2), "%")

            found = True

    if found == False:
        print("No students have attendance shortage.")


def generate_student_report():
    print("\n----- Generate Student Report -----")

    roll = get_roll_number()

    if roll not in students:
        print("Student not found.")
        return

    student = students[roll]
    marks = student["marks"]

    print("\n========== STUDENT REPORT ==========")
    print("Name:", student["name"])
    print("Roll Number:", roll)
    print("------------------------------------")

    for subject in subjects:
        mark = marks[subject]
        grade = calculate_grade(mark)

        print(subject, ":", mark, "| Grade:", grade)
        print("Recommended Study:", study_hours(mark))

    total = calculate_total(marks)
    average = calculate_average(marks)
    result = check_result(student)

    print("------------------------------------")
    print("Total Marks:", total, "/ 500")
    print("Average:", round(average, 2), "%")
    print("Overall Grade:", calculate_grade(average))
    print("Attendance:", student["attendance"], "%")
    print("Final Result:", result)
    print("Performance:", student_performance(average))
    print("====================================")


def main_menu():
    while True:
        print("\n========== STUDENT GRADE MANAGEMENT SYSTEM ==========")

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

        choice = input("\nEnter your choice (1-20): ").strip()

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
            delete_student()

        elif choice == "7":
            update_student_marks()

        elif choice == "8":
            student_ranking()

        elif choice == "9":
            subject_analysis()

        elif choice == "10":
            scholarship_eligibility()

        elif choice == "11":
            re_examination_management()

        elif choice == "12":
            compare_two_students()

        elif choice == "13":
            attendance_management()

        elif choice == "14":
            export_results_to_csv()

        elif choice == "15":
            search_student()

        elif choice == "16":
            grade_distribution()

        elif choice == "17":
            pass_percentage()

        elif choice == "18":
            attendance_shortage_report()

        elif choice == "19":
            generate_student_report()

        elif choice == "20":
            print("Thank you for using Student Grade Management System!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 20.")


main_menu()
