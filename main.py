import json

# Maverick Eats Sales Analytics System
# Developer: Jocelyn Hardison

menu = {
    "Chicken Alfredo": 25.00,
    "Steak Alfredo": 25.00,
    "Cajun Rasta Pasta": 25.00,
    "Lasagna": 25.00,
    "Banana Pudding": 6.00,
    "Lemonade": 3.00
}

sales = {item: 0 for item in menu}


def welcome_message():
    print("\n================================")
    print("        MAVERICK EATS")
    print("     Sales Analytics System")
    print(" Where Flavor and Quality Meet")
    print("================================")


def display_menu():
    print("\nFOOD MENU")

    for number, (item, price) in enumerate(menu.items(), 1):
        print(f"{number}. {item} - ${price:.2f}")


def record_sale():
    display_menu()

    try:
        choice = int(input("\nSelect an item: "))

        if choice < 1 or choice > len(menu):
            print("Invalid menu selection.")
            return

        item = list(menu.keys())[choice - 1]
        quantity = int(input("Enter quantity sold: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        sales[item] += quantity
        revenue = quantity * menu[item]

        print(f"\nRecorded {quantity} {item}.")
        print(f"Revenue added: ${revenue:.2f}")

        save_sales()

    except ValueError:
        print("Please enter a valid number.")


def sales_report():
    total_sold = sum(sales.values())
    total_revenue = 0

    print("\n===== SALES REPORT =====")

    if total_sold == 0:
        print("No sales recorded yet.")
        return

    for item, quantity in sales.items():
        percentage = (quantity / total_sold) * 100
        revenue = quantity * menu[item]
        total_revenue += revenue

        print(f"\n{item}")
        print(f"Quantity sold: {quantity}")
        print(f"Sales percentage: {percentage:.2f}%")
        print(f"Revenue: ${revenue:.2f}")

    print("\n========================")
    print(f"Total items sold: {total_sold}")
    print(f"Total revenue: ${total_revenue:.2f}")


def best_seller():
    if sum(sales.values()) == 0:
        print("No sales recorded yet.")
        return

    highest = max(sales.values())

    print("\nBEST-SELLING ITEMS")

    for item, quantity in sales.items():
        if quantity == highest:
            print(f"{item}: {quantity} sold")


def save_sales():
    with open("sales.json", "w") as file:
        json.dump(sales, file, indent=4)


def load_sales():
    try:
        with open("sales.json", "r") as file:
            saved_sales = json.load(file)

            for item in menu:
                sales[item] = saved_sales.get(item, 0)

    except FileNotFoundError:
        pass


def main():
    load_sales()
    welcome_message()

    while True:
        print("\nMAIN MENU")
        print("1. View Food Menu")
        print("2. Record a Sale")
        print("3. View Sales Report")
        print("4. View Best-Selling Items")
        print("5. Save Sales")
        print("6. Exit")

        choice = input("\nEnter your selection: ")

        if choice == "1":
            display_menu()

        elif choice == "2":
            record_sale()

        elif choice == "3":
            sales_report()

        elif choice == "4":
            best_seller()

        elif choice == "5":
            save_sales()
            print("Sales successfully saved.")

        elif choice == "6":
            save_sales()
            print("Thank you for using Maverick Eats!")
            break

        else:
            print("Invalid selection. Try again.")


if __name__ == "__main__":
    main()
