```python
# ==========================================================
# TEST BENCH
# STUDENT MANAGEMENT SYSTEM
# ==========================================================


students = {}


# ==========================================================
# GRADE CALCULATION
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
# TEST STUDENT 1 - HOSTELER
# ==========================================================

def create_hosteler():

    roll_no = "23A91A0501"

    total_fee = 60000
    paid_fee = 45000

    students[roll_no] = {

        "name": "Rahul",
        "branch": "CSE",
        "section": "A",
        "year": "2nd Year",

        "attendance": 85.5,

        "total_fee": total_fee,
        "paid_fee": paid_fee,
        "pending_fee": total_fee - paid_fee,

        "payment_history": [
            {
                "amount": 20000,
                "date": "10-06-2026"
            },
            {
                "amount": 15000,
                "date": "15-07-2026"
            },
            {
                "amount": 10000,
                "date": "05-08-2026"
            }
        ],

        "marks": 82,
        "grade": "A",
        "performance": "Very Good",

        "projects": "Library Management System, Smart Irrigation",
        "skills": "Python, Verilog, HTML",

        "student_type": "Hosteler",

        # Transport is not required for hostelers
        "transport": "Not Applicable"
    }

    return roll_no


# ==========================================================
# TEST STUDENT 2 - DAY SCHOLAR
# ==========================================================

def create_day_scholar():

    roll_no = "23A91A0502"

    total_fee = 60000
    paid_fee = 30000

    students[roll_no] = {

        "name": "Aisha",
        "branch": "ECE",
        "section": "B",
        "year": "2nd Year",

        "attendance": 91.0,

        "total_fee": total_fee,
        "paid_fee": paid_fee,
        "pending_fee": total_fee - paid_fee,

        "payment_history": [
            {
                "amount": 20000,
                "date": "12-06-2026"
            },
            {
                "amount": 10000,
                "date": "20-07-2026"
            }
        ],

        "marks": 91,
        "grade": "A+",
        "performance": "Excellent",

        "projects": "Smart Blind Stick",
        "skills": "Python, Verilog, MATLAB",

        "student_type": "Day Scholar",

        "transport": "College Bus"
    }

    return roll_no


# ==========================================================
# TEST CASE 1
# ==========================================================

print("==============================================")
print(" STUDENT MANAGEMENT SYSTEM - TEST BENCH")
print("==============================================")


print("\nTEST CASE 1: Add Hosteler")

roll_no_1 = create_hosteler()

if roll_no_1 in students:

    print("Student added successfully.")
    print("Student Type:", students[roll_no_1]["student_type"])
    print("STATUS: PASS")

else:

    print("STATUS: FAIL")


# ==========================================================
# TEST CASE 2
# ==========================================================

print("\nTEST CASE 2: Hosteler Transport Condition")

student = students[roll_no_1]

print("Student Type:", student["student_type"])
print("Transport:", student["transport"])

if (
    student["student_type"] == "Hosteler"
    and student["transport"] == "Not Applicable"
):

    print("Transport correctly skipped for hosteler.")
    print("STATUS: PASS")

else:

    print("STATUS: FAIL")


# ==========================================================
# TEST CASE 3
# ==========================================================

print("\nTEST CASE 3: Fee Calculation")

student = students[roll_no_1]

expected_pending = 60000 - 45000

print("Total Fee: Rs.", student["total_fee"])
print("Paid Fee: Rs.", student["paid_fee"])
print("Pending Fee: Rs.", student["pending_fee"])

if student["pending_fee"] == expected_pending:

    print("Pending fee calculated correctly.")
    print("STATUS: PASS")

else:

    print("STATUS: FAIL")


# ==========================================================
# TEST CASE 4
# ==========================================================

print("\nTEST CASE 4: Multiple Fee Payment History")

history = student["payment_history"]

print("Number of Payments:", len(history))

for payment in history:

    print(
        payment["date"],
        "-> Rs.",
        payment["amount"]
    )

if len(history) == 3:

    print("All payment records stored.")
    print("STATUS: PASS")

else:

    print("STATUS: FAIL")


# ==========================================================
# TEST CASE 5
# ==========================================================

print("\nTEST CASE 5: Attendance")

attendance = student["attendance"]

print("Attendance:", attendance, "%")

if 0 <= attendance <= 100:

    print("Valid attendance percentage.")
    print("STATUS: PASS")

else:

    print("STATUS: FAIL")


# ==========================================================
# TEST CASE 6
# ==========================================================

print("\nTEST CASE 6: Grade Calculation")

marks = 82

grade, performance = calculate_grade(marks)

print("Marks:", marks)
print("Grade:", grade)
print("Performance:", performance)

if grade == "A" and performance == "Very Good":

    print("Grade calculation correct.")
    print("STATUS: PASS")

else:

    print("STATUS: FAIL")


# ==========================================================
# TEST CASE 7
# ==========================================================

print("\nTEST CASE 7: Projects and Skills")

print("Projects:", student["projects"])
print("Skills:", student["skills"])

if (
    student["projects"] != ""
    and student["skills"] != ""
):

    print("Projects and skills stored correctly.")
    print("STATUS: PASS")

else:

    print("STATUS: FAIL")


# ==========================================================
# TEST CASE 8
# ==========================================================

print("\nTEST CASE 8: Add Day Scholar")

roll_no_2 = create_day_scholar()

student_2 = students[roll_no_2]

print("Name:", student_2["name"])
print("Student Type:", student_2["student_type"])
print("Transport:", student_2["transport"])

if (
    student_2["student_type"] == "Day Scholar"
    and student_2["transport"] == "College Bus"
):

    print("Day Scholar transport stored correctly.")
    print("STATUS: PASS")

else:

    print("STATUS: FAIL")


# ==========================================================
# TEST CASE 9
# ==========================================================

print("\nTEST CASE 9: Day Scholar Own Transport")

student_2["transport"] = "Own Transport"

print("Student Type:", student_2["student_type"])
print("Transport:", student_2["transport"])

if (
    student_2["student_type"] == "Day Scholar"
    and student_2["transport"] == "Own Transport"
):

    print("Own transport stored correctly.")
    print("STATUS: PASS")

else:

    print("STATUS: FAIL")


# ==========================================================
# FINAL RESULT
# ==========================================================

print("\n==============================================")
print("        ALL TEST CASES COMPLETED")
print("==============================================")
```
