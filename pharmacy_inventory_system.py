# Pharmacy Inventory System
# Uses loops, conditional statements, counters, and accumulators.

print("=" * 50)
print("             PHARMACY INVENTORY SYSTEM")
print("=" * 50)

try:
    product_count = int(input("How many products do you want to enter? "))

    if product_count <= 0:
        print("Error: Product count must be greater than zero.")
    else:
        total_units = 0                 # Accumulator: total quantity of all products
        total_inventory_value = 0.0     # Accumulator: total stock value
        low_stock_count = 0             # Counter: products with low stock
        out_of_stock_count = 0          # Counter: products with zero stock

        for number in range(1, product_count + 1):
            print(f"\nEnter details for product {number}")

            product_name = input("Product name: ").strip()
            if not product_name:
                print("Error: Product name cannot be empty. Please restart the program.")
                break

            try:
                quantity = int(input("Available quantity: "))
                unit_price = float(input("Price per unit (Rs.): "))

                if quantity < 0 or unit_price < 0:
                    print("Error: Quantity and price cannot be negative. Please restart the program.")
                    break

                product_value = quantity * unit_price
                total_units += quantity
                total_inventory_value += product_value

                if quantity == 0:
                    stock_status = "OUT OF STOCK"
                    out_of_stock_count += 1
                elif quantity <= 10:
                    stock_status = "LOW STOCK"
                    low_stock_count += 1
                else:
                    stock_status = "IN STOCK"

                print(f"Product value: Rs. {product_value:,.2f}")
                print(f"Stock status : {stock_status}")

            except ValueError:
                print("Error: Quantity must be a whole number and price must be numeric.")
                break
        else:
            print("\n" + "=" * 50)
            print("              INVENTORY SUMMARY REPORT")
            print("=" * 50)
            print(f"Total products entered : {product_count}")
            print(f"Total units in stock   : {total_units}")
            print(f"Low-stock products     : {low_stock_count}")
            print(f"Out-of-stock products  : {out_of_stock_count}")
            print(f"Total inventory value  : Rs. {total_inventory_value:,.2f}")

            if out_of_stock_count > 0:
                print("Action required        : Restock out-of-stock products.")
            elif low_stock_count > 0:
                print("Action required        : Review low-stock products.")
            else:
                print("Action required        : No restocking required.")

            print("=" * 50)

except ValueError:
    print("Error: Please enter a valid whole number for product count.")
