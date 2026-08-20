```python
# ==========================================================
# STUDENT MANAGEMENT SYSTEM
# ==========================================================

students = {}


# ==========================================================
# CALCULATE GRADE AND PERFORMANCE
# ==========================================================

def calculate_grade(marks):

    if marks >= 90:
        return "A+", "Excellent"
    elif marks >= 80:
        return "A", "Very Good"
    elif marks >= 70:
        return "B", "Good"
    elif marks >= 60:
        return "C", "Average"
    elif marks >= 50:
        return "D", "Needs Improvement"
    else:
        return "F", "Poor"


# ==========================================================
# ADD STUDENT
# ==========================================================

def add_student():

    print("\n========== ADD STUDENT ==========")

    roll_no = input("Enter Roll Number: ")

    if roll_no in students:
        print("Student already exists.")
        return

    name = input("Enter Student Name: ")
    branch = input("Enter Branch/Course: ")
    section = input("Enter Section: ")
    year = input("Enter Year: ")

    # -----------------------------
    # Attendance
    # -----------------------------

    attendance = float(
        input("Enter Overall Attendance (%): ")
    )

    # -----------------------------
    # Fee Details
    # -----------------------------

    total_fee = float(
        input("Enter Total Fee: Rs. ")
    )

    paid_fee = float(
        input("Enter Initial Paid Fee: Rs. ")
    )

    payment_history = []

    if paid_fee > 0:

        payment_date = input(
            "Enter Initial Payment Date (DD-MM-YYYY): "
        )

        payment_history.append({
            "amount": paid_fee,
            "date": payment_date
        })

    pending_fee = total_fee - paid_fee

    # -----------------------------
    # Academic Details
    # -----------------------------

    marks = float(
        input("Enter Average Marks (%): ")
    )

    grade, performance = calculate_grade(marks)

    # -----------------------------
    # Projects and Skills
    # -----------------------------

    projects = input(
        "Enter Projects (separate using commas): "
    )

    skills = input(
        "Enter Skills (separate using commas): "
    )

    # -----------------------------
    # Student Type
    # -----------------------------

    student_type = input(
        "Day Scholar or Hosteler: "
    ).strip().lower()

    if student_type == "hosteler":

        student_type = "Hosteler"

        # No transport information needed
        transport = "Not Applicable"

    else:

        student_type = "Day Scholar"

        transport = input(
            "College Bus or Own Transport: "
        ).strip()

    # -----------------------------
    # Store Student
    # -----------------------------

    students[roll_no] = {

        "name": name,
        "branch": branch,
        "section": section,
        "year": year,

        "attendance": attendance,

        "total_fee": total_fee,
        "paid_fee": paid_fee,
        "pending_fee": pending_fee,
        "payment_history": payment_history,

        "marks": marks,
        "grade": grade,
        "performance": performance,

        "projects": projects,
        "skills": skills,

        "student_type": student_type,
        "transport": transport
    }

    print("\nStudent added successfully.")


# ==========================================================
# DISPLAY FEE PAYMENT HISTORY
# ==========================================================

def display_fee_history(student):

    print("\n--- FEE DETAILS ---")

    print(
        "Total Fee: Rs.",
        student["total_fee"]
    )

    print(
        "Total Paid: Rs.",
        student["paid_fee"]
    )

    print(
        "Pending Fee: Rs.",
        student["pending_fee"]
    )

    print("\nPayment History")
    print("----------------------------")

    if len(student["payment_history"]) == 0:

        print("No payments recorded.")

    else:

        for payment in student["payment_history"]:

            print(
                payment["date"],
                " --> Rs.",
                payment["amount"]
            )


# ==========================================================
# SEARCH STUDENT
# ==========================================================

def search_student():

    print("\n========== SEARCH STUDENT ==========")

    roll_no = input("Enter Roll Number: ")

    if roll_no not in students:

        print("Student not found.")
        return

    display_student(
        roll_no,
        students[roll_no]
    )


# ==========================================================
# DISPLAY STUDENT
# ==========================================================

def display_student(roll_no, student):

    print("\n==========================================")
    print("           STUDENT DETAILS")
    print("==========================================")

    print("\n--- COLLEGE DETAILS ---")

    print("Name:", student["name"])
    print("Roll Number:", roll_no)
    print("Branch/Course:", student["branch"])
    print("Section:", student["section"])
    print("Year:", student["year"])

    print("\n--- ATTENDANCE ---")

    print(
        "Overall Attendance:",
        student["attendance"],
        "%"
    )

    display_fee_history(student)

    print("\n--- ACADEMIC DETAILS ---")

    print(
        "Average Marks:",
        student["marks"],
        "%"
    )

    print(
        "Grade:",
        student["grade"]
    )

    print(
        "Performance:",
        student["performance"]
    )

    print("\n--- PROJECTS & SKILLS ---")

    print(
        "Projects:",
        student["projects"]
    )

    print(
        "Skills:",
        student["skills"]
    )

    print("\n--- ACCOMMODATION & TRANSPORT ---")

    print(
        "Student Type:",
        student["student_type"]
    )

    # Transport shown only for Day Scholars

    if student["student_type"] == "Day Scholar":

        print(
            "Transport:",
            student["transport"]
        )

    else:

        print(
            "Transport: Not Applicable"
        )

    print("==========================================")


# ==========================================================
# UPDATE FEE
# ==========================================================

def update_fee():

    print("\n========== UPDATE FEE ==========")

    roll_no = input("Enter Roll Number: ")

    if roll_no not in students:

        print("Student not found.")
        return

    student = students[roll_no]

    payment = float(
        input("Enter Payment Amount: Rs. ")
    )

    payment_date = input(
        "Enter Payment Date (DD-MM-YYYY): "
    )

    student["paid_fee"] += payment

    student["pending_fee"] = (
        student["total_fee"]
        - student["paid_fee"]
    )

    student["payment_history"].append({

        "amount": payment,
        "date": payment_date
    })

    print("\nPayment added successfully.")

    print(
        "Total Paid: Rs.",
        student["paid_fee"]
    )

    print(
        "Pending Fee: Rs.",
        student["pending_fee"]
    )


# ==========================================================
# UPDATE ATTENDANCE
# ==========================================================

def update_attendance():

    print("\n========== UPDATE ATTENDANCE ==========")

    roll_no = input("Enter Roll Number: ")

    if roll_no not in students:

        print("Student not found.")
        return

    attendance = float(
        input("Enter New Attendance (%): ")
    )

    students[roll_no]["attendance"] = attendance

    print("Attendance updated successfully.")


# ==========================================================
# UPDATE MARKS
# ==========================================================

def update_marks():

    print("\n========== UPDATE MARKS ==========")

    roll_no = input("Enter Roll Number: ")

    if roll_no not in students:

        print("Student not found.")
        return

    marks = float(
        input("Enter New Average Marks (%): ")
    )

    grade, performance = calculate_grade(marks)

    students[roll_no]["marks"] = marks
    students[roll_no]["grade"] = grade
    students[roll_no]["performance"] = performance

    print("Marks updated successfully.")
    print("Grade:", grade)
    print("Performance:", performance)


# ==========================================================
# UPDATE PROJECTS AND SKILLS
# ==========================================================

def update_projects_skills():

    print(
        "\n========== UPDATE PROJECTS & SKILLS =========="
    )

    roll_no = input("Enter Roll Number: ")

    if roll_no not in students:

        print("Student not found.")
        return

    projects = input(
        "Enter Projects (separate using commas): "
    )

    skills = input(
        "Enter Skills (separate using commas): "
    )

    students[roll_no]["projects"] = projects
    students[roll_no]["skills"] = skills

    print(
        "Projects and skills updated successfully."
    )


# ==========================================================
# DISPLAY ALL STUDENTS
# ==========================================================

def display_all_students():

    print("\n========== ALL STUDENTS ==========")

    if not students:

        print("No student records found.")
        return

    for roll_no, student in students.items():

        print("\n------------------------------------------")

        print(
            "Name:",
            student["name"]
        )

        print(
            "Roll Number:",
            roll_no
        )

        print(
            "Branch:",
            student["branch"]
        )

        print(
            "Section:",
            student["section"]
        )

        print(
            "Year:",
            student["year"]
        )

        print(
            "Attendance:",
            student["attendance"],
            "%"
        )

        print(
            "Marks:",
            student["marks"],
            "%"
        )

        print(
            "Grade:",
            student["grade"]
        )

        print(
            "Pending Fee: Rs.",
            student["pending_fee"]
        )

        print(
            "Student Type:",
            student["student_type"]
        )

        if student["student_type"] == "Day Scholar":

            print(
                "Transport:",
                student["transport"]
            )


# ==========================================================
# MAIN MENU
# ==========================================================

while True:

    print("\n==========================================")
    print("        STUDENT MANAGEMENT SYSTEM")
    print("==========================================")

    print("1. Add Student")
    print("2. Search Student")
    print("3. Display All Students")
    print("4. Update Attendance")
    print("5. Add Fee Payment")
    print("6. Update Marks")
    print("7. Update Projects & Skills")
    print("8. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        search_student()

    elif choice == "3":
        display_all_students()

    elif choice == "4":
        update_attendance()

    elif choice == "5":
        update_fee()

    elif choice == "6":
        update_marks()

    elif choice == "7":
        update_projects_skills()

    elif choice == "8":
        print(
            "\nThank you for using Student Management System."
        )
        break

    else:
        print("Invalid choice.")
```
