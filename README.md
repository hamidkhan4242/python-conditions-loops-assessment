Python Conditions and Loops Assessment

Project Overview

This project contains two beginner-level Python console applications developed for a programming assessment, along with an automated unit test suite. The first application evaluates students for university scholarships using conditional statements. The second application records pharmacy products and creates an inventory summary using loops, conditions, counters, and accumulators.

Project Structure

python-conditions-loops-assessment/
├── student_scholarship_system.py
├── pharmacy_inventory_system.py
├── test.py
└── README.md


Application 1: Student Scholarship System

Description

The Student Scholarship System collects a student's name, academic marks, attendance percentage, and monthly family income. It validates the entered information and checks the scholarship rules.

Eligibility Rules

Academic marks must be at least 80%.

Attendance must be at least 85%.

Monthly family income must be Rs. 50,000 or less.

Students with marks of 90% or above receive a Full Scholarship.

Eligible students with marks from 80% to below 90% receive a Partial Scholarship.

If one or more eligibility requirements are not met, the program displays each reason for ineligibility.

Python Concepts Used

input() and output with print()

Variables and data types (str, float)

Type conversion

Input validation using try and except

Conditional statements: if, elif, and else

Logical operator: and

Lists and append() to collect ineligibility reasons

for loop to display all reasons

Application 2: Pharmacy Inventory System

Description

The Pharmacy Inventory System asks how many products the user wants to enter. It then collects each product's name, available quantity, and price per unit. It calculates the value of each product's stock, identifies stock levels, and displays a final inventory summary.

Stock Rules

Quantity equal to 0: Out of Stock

Quantity from 1 to 10: Low Stock

Quantity greater than 10: In Stock

Product stock value = Quantity × Price per Unit

Python Concepts Used

input() and print()

Variables and numeric data types

Type conversion using int() and float()

for loop and range() to process multiple products

Conditional statements: if, elif, and else

Counters: low_stock_count and out_of_stock_count

Accumulators: total_units and total_inventory_value

Arithmetic operators

Input validation using try and except

Formatted output using f-strings

Automated Tests (test.py)

Description

The test.py file uses Python's built-in unittest and subprocess modules to simulate user console inputs and automatically verify outputs and error handling across both applications.

Test Coverage

Student Scholarship System: Full scholarship, partial scholarship, multiple ineligibility reasons, empty name validation, out-of-range marks, and non-numeric input errors.

Pharmacy Inventory System: Mixed stock levels (IN STOCK, LOW STOCK, OUT OF STOCK), accumulator totals, restocking action messages, zero/negative product counts, and negative quantities.

Requirements

Python 3.x

No external libraries are required.

How to Run the Programs

Download or clone this repository.

Open a terminal or command prompt in the project folder.

Run the scholarship application:

python student_scholarship_system.py


Run the pharmacy inventory application:

python pharmacy_inventory_system.py


Run the automated test suite:

python test.py


On some systems, use python3 instead of python.

Sample Execution 1: Student Scholarship System

Sample Input

Enter student name: Ali Ahmed
Enter academic marks (0-100): 92
Enter attendance percentage (0-100): 90
Enter monthly family income (Rs.): 40000


Sample Output

SCHOLARSHIP EVALUATION REPORT
Student Name          : Ali Ahmed
Academic Marks        : 92.00%
Attendance            : 90.00%
Monthly Family Income : Rs. 40,000.00
Eligibility Status    : ELIGIBLE
Scholarship Award     : FULL SCHOLARSHIP


Another example: if marks are 75%, attendance is 80%, and income is Rs. 60,000, the student is not eligible. The report displays all three reasons.

Sample Execution 2: Pharmacy Inventory System

Sample Input

How many products do you want to enter? 3

Enter details for product 1
Product name: Paracetamol
Available quantity: 20
Price per unit (Rs.): 10

Enter details for product 2
Product name: Cough Syrup
Available quantity: 5
Price per unit (Rs.): 150

Enter details for product 3
Product name: Vitamin Tablets
Available quantity: 0
Price per unit (Rs.): 200


Sample Output

Product value: Rs. 200.00
Stock status : IN STOCK

Product value: Rs. 750.00
Stock status : LOW STOCK

Product value: Rs. 0.00
Stock status : OUT OF STOCK

INVENTORY SUMMARY REPORT
Total products entered : 3
Total units in stock   : 25
Low-stock products     : 1
Out-of-stock products  : 1
Total inventory value  : Rs. 950.00
Action required        : Restock out-of-stock products.


GitHub Submission Instructions

Sign in to your GitHub account.

Create a new repository named python-conditions-loops-assessment.

Add the Python files (student_scholarship_system.py, pharmacy_inventory_system.py, test.py) and this README.md file to the repository.

Commit the files with a message such as Add Python assessment applications and unit tests.

Confirm that all four files are visible in the repository.

Copy the repository URL and submit it on your LMS along with the required files.

Example repository URL format:

https://github.com/YOUR-USERNAME/python-conditions-loops-assessment


Replace YOUR-USERNAME with your GitHub username.

Note

The pharmacy inventory requirements provided for this assessment specify loops, conditional logic, counters, and accumulators, but do not provide exact stock thresholds or a detailed input/output specification. This implementation uses a clearly stated example rule: 0 units means out of stock, 1–10 units means low stock, and more than 10 units means in stock.
