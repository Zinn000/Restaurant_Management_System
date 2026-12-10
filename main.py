

from menu_item import MenuItem
from restaurant import Restaurant


# Create the restaurant
restaurant = Restaurant("Happy Food Restaurant")

# Add some default food items
restaurant.add_food_item(
    MenuItem("Cheeseburger", 8.50, "Main Course")
)

restaurant.add_food_item(
    MenuItem("Margherita Pizza", 10.00, "Main Course")
)

restaurant.add_food_item(
    MenuItem("Caesar Salad", 7.00, "Starter")
)


# Main program
while True:

    print("\n================================")
    print("      HAPPY FOOD RESTAURANT")
    print("================================")
    print("1. Display food menu")
    print("2. Add food item")
    print("3. Remove food item")
    print("4. Create customer order")
    print("5. Add food to customer order")
    print("6. View customer order")
    print("7. Calculate bill")
    print("8. Save customer order")
    print("9. View saved orders")
    print("10. Exit")
    print("================================")

    try:
        choice = int(input("Please choose an option: "))

        # Display food menu
        if choice == 1:
            restaurant.display_menu()

        # Add food item

        elif choice == 2:
            name = input("Enter food name: ")

            if not name.strip():
                print("Food name cannot be empty.")
                continue

            try:
                price = float(input("Enter food price: "))

                if price <= 0:
                    print("Price must be greater than zero.")
                    continue

            except ValueError:
                print("Please enter a valid price.")
                continue

            category = input("Enter food category: ")

            if not category.strip():
                print("Category cannot be empty.")
                continue

            item = MenuItem(name, price, category)
            restaurant.add_food_item(item)


        # Remove food item
        elif choice == 3:
            name = input("Enter food name to remove: ")
            restaurant.remove_food_item(name)

        # Create customer order
        elif choice == 4:
            restaurant.create_order()

        # Add food to customer order
        elif choice == 5:
            name = input("Enter food name: ")
            quantity = int(input("Enter quantity: "))

            restaurant.add_to_order(name, quantity)

        # View customer order
        elif choice == 6:
            restaurant.display_order()

        # Calculate bill
        elif choice == 7:
            total = restaurant.calculate_bill()
            print(f"Total bill: €{total:.2f}")

        # Save customer order
        elif choice == 8:
            restaurant.save_order()

        # View saved orders
        elif choice == 9:
            restaurant.view_saved_orders()

        # Exit program
        elif choice == 10:
            print("Thank you for visiting our restaurant!")
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1 to 10.")

    except ValueError:
        print("Invalid input. Please enter a valid number.")


    except (TypeError, ValueError) as error:

        print("Invalid input:", error)


    except OSError as error:

        print("File error:", error)
