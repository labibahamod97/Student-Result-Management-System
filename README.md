# Student Result Management System

A console-based Python project for managing student marks and results,
prepared for the CSE101 assignment.

## Student Information

-   **Name:** Labib Ahamod
-   **Student ID:** 0432410005101133
-   **Project:** Student Result Management System
-   **Language:** Python

## Features

-   Add students with a unique ID, name, and marks for three courses.
-   Validate marks between 0 and 100 and prevent duplicate IDs.
-   Display all students with total marks, average, and letter grade.
-   Search for a student by ID.
-   Show the class topper and class average.
-   List students who failed at least one course (a mark below 40).
-   Save records to a text file and load them when the program starts.
-   Use a menu that repeats until the user chooses **Exit**.

## Grade Scale

     Average Grade
  ---------- -------
     80--100 A+
      70--79 A
      60--69 B
      50--59 C
      40--49 D
    Below 40 F

## Requirements

-   Python 3
-   No third-party Python packages required.

## How to Run

1.  Download or clone this repository.

2.  Open a terminal in the project folder.

3.  Run:

    ``` bash
    python 1133_Project.py
    ```

    On some systems, use `python3` instead of `python`.

## Menu Options

1.  Add student
2.  Display all students
3.  Search student by ID
4.  Show class topper
5.  Show class average
6.  Show failed students
7.  Save records
8.  Exit

Enter the option number and follow the terminal prompts.

## Data Storage

Records are stored in `student_records.txt` in the same directory as the
Python program. The program loads this file at startup and saves records
when **Save records** or **Exit** is selected.

Each record uses this format:

``` text
student_id|student_name|mark1,mark2,mark3
```

Keep this file in the project directory to load previously saved
records.

## Project Structure

``` text
.
├── 1133_Project.py
├── README.md
└── student_records.txt   # Created when records are saved
```

## Concepts Used

-   Variables and input/output
-   Conditional statements (`if`, `elif`, `else`)
-   `for` and `while` loops
-   Lists and dictionaries
-   Custom functions
-   File handling
-   Input validation

## Notes

-   Use a unique ID for every student.
-   Enter numeric marks from 0 to 100 for each of the three courses.
-   A student is considered failed if any course mark is below 40.
-   The class average is the average of the students' individual
    three-course averages.

## Academic Integrity

This repository is intended for the student's CSE101 assignment. Make
sure you understand the code and can explain how its functions work.
