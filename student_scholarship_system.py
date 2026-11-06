# University Scholarship Eligibility System
# Uses conditional statements (if, elif, else) and input validation.

print("=" * 45)
print("       UNIVERSITY SCHOLARSHIP SYSTEM")
print("=" * 45)

name = input("Enter student name: ").strip()

if not name:
    print("Error: Student name cannot be empty.")
else:
    try:
        marks = float(input("Enter academic marks (0-100): "))
        attendance = float(input("Enter attendance percentage (0-100): "))
        income = float(input("Enter monthly family income (Rs.): "))

        if marks < 0 or marks > 100:
            print("Error: Academic marks must be between 0 and 100.")
        elif attendance < 0 or attendance > 100:
            print("Error: Attendance must be between 0 and 100.")
        elif income < 0:
            print("Error: Monthly family income cannot be negative.")
        else:
            reasons = []

            if marks < 80:
                reasons.append("Academic marks are below 80%.")
            if attendance < 85:
                reasons.append("Attendance is below 85%.")
            if income > 50000:
                reasons.append("Monthly family income is above Rs. 50,000.")

            print("\n" + "=" * 45)
            print("          SCHOLARSHIP EVALUATION REPORT")
            print("=" * 45)
            print(f"Student Name          : {name}")
            print(f"Academic Marks        : {marks:.2f}%")
            print(f"Attendance            : {attendance:.2f}%")
            print(f"Monthly Family Income : Rs. {income:,.2f}")

            if marks >= 80 and attendance >= 85 and income <= 50000:
                if marks >= 90:
                    print("Eligibility Status    : ELIGIBLE")
                    print("Scholarship Award     : FULL SCHOLARSHIP")
                elif marks >= 80:
                    print("Eligibility Status    : ELIGIBLE")
                    print("Scholarship Award     : PARTIAL SCHOLARSHIP")
            else:
                print("Eligibility Status    : NOT ELIGIBLE")
                print("Scholarship Award     : NONE")
                print("Reason(s):")
                for reason in reasons:
                    print(f"- {reason}")

            print("=" * 45)

    except ValueError:
        print("Error: Please enter valid numeric values for marks, attendance, and income.")
