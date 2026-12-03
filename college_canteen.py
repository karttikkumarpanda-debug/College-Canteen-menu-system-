print("Welcome to College Canteen!")

Menu = {
    1: ("Tea", 10),
    2: ("Sandwich", 30),
    3: ("Noodles", 60),
    4: ("Burger", 50),
    5: ("Chocolate shake", 70)
}

total = 0

print("===== COLLEGE CANTEEN =====")

while True:
    print("\n----- FOOD MENU -----")
    for key, value in Menu.items():
        print(f"{key}. {value[0]} - Rs. {value[1]}")

    try:
        choice = int(input("Enter food item number: "))

        if choice in Menu:
            food_name, price = Menu[choice]

            quantity = int(input("Enter quantity: "))

            if quantity > 0:
                subtotal = price * quantity
                total += subtotal

                print("Item:", food_name)
                print("Quantity:", quantity)
                print("Subtotal: Rs.", subtotal)
            else:
                print("Quantity must be greater than 0.")
        else:
            print("Invalid menu selection!")

    except ValueError:
        print("Please enter a valid number.")

    more = input("Do you want to order more? (Yes/No): ")
    if more.strip().lower() != "yes":
        break

print("\n===== FINAL BILL =====")
print("Total Amount: Rs.", total)
print("Thank you for visiting!")
