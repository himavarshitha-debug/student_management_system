# Student Management System

## 1. Project Description

The **Student Management System** is a Python-based project used to maintain important information about college students in one place.

The system stores student details such as name, roll number, branch, section, year, attendance, fee information, academic performance, projects, skills, accommodation type, and transportation details.

The system also maintains a complete **fee payment history**, including the amount paid and the date of every payment.

## 2. Student Information

The system stores the following information:

### College Details

* Student Name
* Roll Number
* Branch/Course
* Section
* Year

### Attendance

* Overall Attendance Percentage

### Fee Details

* Total Fee
* Total Paid Fee
* Pending Fee
* Payment Amount
* Payment Date
* Complete Payment History

### Academic Details

* Average Marks
* Grade
* Performance Analysis

### Skills and Projects

* Projects completed by the student
* Technical and other skills

### Accommodation

* Day Scholar
* Hosteler

### Transportation

If the student is a **Day Scholar**, the system asks for:

* College Bus
* Own Transport

If the student is a **Hosteler**, transportation information is not required and is automatically stored as:

```text
Not Applicable
```

## 3. Grade System

The program automatically determines the grade and performance from the average marks.

|    Marks | Grade | Performance       |
| -------: | :---: | ----------------- |
|   90–100 |   A+  | Excellent         |
|    80–89 |   A   | Very Good         |
|    70–79 |   B   | Good              |
|    60–69 |   C   | Average           |
|    50–59 |   D   | Needs Improvement |
| Below 50 |   F   | Poor              |

## 4. Fee Management

The system calculates the pending fee automatically.

```text
Pending Fee = Total Fee - Total Paid Fee
```

It also stores every payment separately.

Example:

```text
Payment History
------------------------------
10-06-2026 → Rs. 20,000
15-07-2026 → Rs. 15,000
05-08-2026 → Rs. 10,000

Total Fee   : Rs. 60,000
Total Paid  : Rs. 45,000
Pending Fee : Rs. 15,000
```

When another payment is made, it is added to the payment history instead of replacing the previous payment.

## 5. Main Features

1. Add Student
2. Search Student
3. Display All Students
4. Update Attendance
5. Add Fee Payment
6. Update Marks
7. Update Projects and Skills
8. Store complete fee payment history
9. Automatically calculate pending fee
10. Automatically calculate grade
11. Automatically analyze performance
12. Store Day Scholar/Hosteler information
13. Ask transportation details only for Day Scholars

## 6. Project Files

```text
Student_Management_System/
│
├── student_management.py
├── test_student_management.py
├── README.md
└── sample_output.txt
```

## 7. Requirements

* Python 3.x
* VS Code / PyCharm / IDLE
* No external Python libraries are required.

## 8. How to Run

Open the project folder in the terminal.

Run the main program:

```bash
python student_management.py
```

Run the test bench:

```bash
python test_student_management.py
```

## 9. Example: Hosteler

When adding a hosteler:

```text
Day Scholar or Hosteler: Hosteler
```

The program does not ask for transportation.

The stored information becomes:

```text
Student Type: Hosteler
Transport: Not Applicable
```

## 10. Example: Day Scholar

When adding a day scholar:

```text
Day Scholar or Hosteler: Day Scholar
College Bus or Own Transport: College Bus
```

The system stores:

```text
Student Type: Day Scholar
Transport: College Bus
```

## 11. Advantages

* Easy to use
* Stores complete student information
* Maintains fee payment history
* Reduces manual record keeping
* Automatically calculates pending fees
* Automatically assigns grades
* Provides basic performance analysis
* Stores student projects and skills
* Separates hostel and transport information logically

## 12. Future Scope

The project can be extended by adding:

* Database connectivity
* Login system
* Faculty login
* Student login
* Graphical User Interface
* Attendance reports
* Semester-wise marks
* Multiple subject marks
* PDF report generation
* Student ID card generation
* Email/SMS notifications
* Web-based college portal
* Admin dashboard
