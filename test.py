import unittest
import subprocess
import sys


def run_script(script_name, user_inputs):
    """Helper function to run a console script with simulated user inputs."""
    input_str = "\n".join(str(x) for x in user_inputs) + "\n"
    result = subprocess.run(
        [sys.executable, script_name],
        input=input_str,
        text=True,
        capture_output=True
    )
    return result.stdout


class TestStudentScholarshipSystem(unittest.TestCase):
    SCRIPT = "student_scholarship_system.py"

    def test_full_scholarship(self):
        output = run_script(self.SCRIPT, ["Ali Ahmed", 92, 90, 40000])
        self.assertIn("Eligibility Status    : ELIGIBLE", output)
        self.assertIn("Scholarship Award     : FULL SCHOLARSHIP", output)

    def test_partial_scholarship(self):
        output = run_script(self.SCRIPT, ["Sara Khan", 85, 88, 50000])
        self.assertIn("Eligibility Status    : ELIGIBLE", output)
        self.assertIn("Scholarship Award     : PARTIAL SCHOLARSHIP", output)

    def test_ineligible_all_reasons(self):
        output = run_script(self.SCRIPT, ["Usman Tariq", 75, 80, 60000])
        self.assertIn("Eligibility Status    : NOT ELIGIBLE", output)
        self.assertIn("Scholarship Award     : NONE", output)
        self.assertIn("Academic marks are below 80%.", output)
        self.assertIn("Attendance is below 85%.", output)
        self.assertIn("Monthly family income is above Rs. 50,000.", output)

    def test_empty_name(self):
        output = run_script(self.SCRIPT, [""])
        self.assertIn("Error: Student name cannot be empty.", output)

    def test_invalid_marks_range(self):
        output = run_script(self.SCRIPT, ["Ayesha", 105, 90, 30000])
        self.assertIn("Error: Academic marks must be between 0 and 100.", output)

    def test_non_numeric_input(self):
        output = run_script(self.SCRIPT, ["Bilal", "abc", 90, 30000])
        self.assertIn("Error: Please enter valid numeric values for marks, attendance, and income.", output)


class TestPharmacyInventorySystem(unittest.TestCase):
    SCRIPT = "pharmacy_inventory_system.py"

    def test_mixed_stock_levels(self):
        inputs = [
            3,
            "Paracetamol", 20, 10,
            "Cough Syrup", 5, 150,
            "Vitamin Tablets", 0, 200
        ]
        output = run_script(self.SCRIPT, inputs)
        self.assertIn("Stock status : IN STOCK", output)
        self.assertIn("Stock status : LOW STOCK", output)
        self.assertIn("Stock status : OUT OF STOCK", output)
        self.assertIn("Total products entered : 3", output)
        self.assertIn("Total units in stock   : 25", output)
        self.assertIn("Low-stock products     : 1", output)
        self.assertIn("Out-of-stock products  : 1", output)
        self.assertIn("Total inventory value  : Rs. 950.00", output)
        self.assertIn("Action required        : Restock out-of-stock products.", output)

    def test_all_in_stock(self):
        inputs = [2, "Panadol", 50, 20, "Brufen", 30, 50]
        output = run_script(self.SCRIPT, inputs)
        self.assertIn("Total inventory value  : Rs. 2,500.00", output)
        self.assertIn("Action required        : No restocking required.", output)

    def test_low_stock_action(self):
        inputs = [1, "Bandage", 10, 25]
        output = run_script(self.SCRIPT, inputs)
        self.assertIn("Stock status : LOW STOCK", output)
        self.assertIn("Action required        : Review low-stock products.", output)

    def test_invalid_product_count(self):
        output = run_script(self.SCRIPT, [0])
        self.assertIn("Error: Product count must be greater than zero.", output)

    def test_negative_quantity(self):
        inputs = [1, "Aspirin", -5, 15]
        output = run_script(self.SCRIPT, inputs)
        self.assertIn("Error: Quantity and price cannot be negative. Please restart the program.", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
