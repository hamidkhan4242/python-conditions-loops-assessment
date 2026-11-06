# Python Conditions and Loops Assessment

## Project Overview

This project contains two beginner-level Python console applications developed for a programming assessment. The first application evaluates students for university scholarships using conditional statements. The second application records pharmacy products and creates an inventory summary using loops, conditions, counters, and accumulators.

## Project Structure

```text
python-conditions-loops-assessment/
├── student_scholarship_system.py
├── pharmacy_inventory_system.py
└── README.md
```

## Application 1: Student Scholarship System

### Description

The Student Scholarship System collects a student's name, academic marks, attendance percentage, and monthly family income. It validates the entered information and checks the scholarship rules.

### Eligibility Rules

- Academic marks must be at least 80%.
- Attendance must be at least 85%.
- Monthly family income must be Rs. 50,000 or less.
- Students with marks of 90% or above receive a Full Scholarship.
- Eligible students with marks from 80% to below 90% receive a Partial Scholarship.
- If one or more eligibility requirements are not met, the program displays each reason for ineligibility.

### Python Concepts Used

- `input()` and output with `print()`
- Variables and data types (`str`, `float`)
- Type conversion
- Input validation using `try` and `except`
- Conditional statements: `if`, `elif`, and `else`
- Logical operator: `and`
- Lists and `append()` to collect ineligibility reasons
- `for` loop to display all reasons

## Application 2: Pharmacy Inventory System

### Description

The Pharmacy Inventory System asks how many products the user wants to enter. It then collects each product's name, available quantity, and price per unit. It calculates the value of each product's stock, identifies stock levels, and displays a final inventory summary.

### Stock Rules

- Quantity equal to 0: Out of Stock
- Quantity from 1 to 10: Low Stock
- Quantity greater than 10: In Stock
- Product stock value = Quantity × Price per Unit

### Python Concepts Used

- `input()` and `print()`
- Variables and numeric data types
- Type conversion using `int()` and `float()`
- `for` loop and `range()` to process multiple products
- Conditional statements: `if`, `elif`, and `else`
- Counters: `low_stock_count` and `out_of_stock_count`
- Accumulators: `total_units` and `total_inventory_value`
- Arithmetic operators
- Input validation using `try` and `except`
- Formatted output using f-strings

## Requirements

- Python 3.x
- No external libraries are required.

## How to Run the Programs

1. Download or clone this repository.
2. Open a terminal or command prompt in the project folder.
3. Run the scholarship application:

   ```bash
   python student_scholarship_system.py
   ```

4. Run the pharmacy inventory application:

   ```bash
   python pharmacy_inventory_system.py
   ```

On some systems, use `python3` instead of `python`.

## Sample Execution 1: Student Scholarship System

### Sample Input

```text
Enter student name: Ali Ahmed
Enter academic marks (0-100): 92
Enter attendance percentage (0-100): 90
Enter monthly family income (Rs.): 40000
```

### Sample Output

```text
SCHOLARSHIP EVALUATION REPORT
Student Name          : Ali Ahmed
Academic Marks        : 92.00%
Attendance            : 90.00%
Monthly Family Income : Rs. 40,000.00
Eligibility Status    : ELIGIBLE
Scholarship Award     : FULL SCHOLARSHIP
```

Another example: if marks are 75%, attendance is 80%, and income is Rs. 60,000, the student is not eligible. The report displays all three reasons.

## Sample Execution 2: Pharmacy Inventory System

### Sample Input

```text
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
```

### Sample Output

```text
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
```

## GitHub Submission Instructions

1. Sign in to your GitHub account.
2. Create a new repository named `python-conditions-loops-assessment`.
3. Add the two Python files and this `README.md` file to the repository.
4. Commit the files with a message such as `Add Python assessment applications`.
5. Confirm that all three files are visible in the repository.
6. Copy the repository URL and submit it on your LMS along with the three required files.

Example repository URL format:

```text
https://github.com/YOUR-USERNAME/python-conditions-loops-assessment
```

Replace `YOUR-USERNAME` with your GitHub username.

## Note

The pharmacy inventory requirements provided for this assessment specify loops, conditional logic, counters, and accumulators, but do not provide exact stock thresholds or a detailed input/output specification. This implementation uses a clearly stated example rule: 0 units means out of stock, 1–10 units means low stock, and more than 10 units means in stock.
