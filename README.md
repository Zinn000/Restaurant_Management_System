# Restaurant Management System

## Project Description

This is a Python-based Restaurant Management System developed for the B100 assessment. It is a console-based application designed to manage restaurant menu items and customer orders.

## Features

- Display restaurant menu items.
- Add new food items to the menu.
- Manage customer orders.
- Calculate order totals.
- Save and read order information using a CSV file.
- Validate user input and handle errors.

## Project Files

- `main.py`: Runs the main program and displays the interactive menu.
- `menu_item.py`: Defines the MenuItem class.
- `menu.py`: Defines the Menu class.
- `order.py`: Defines the Order class.
- `restaurant.py`: Defines the Restaurant class.
- `orders.csv`: Stores order information.

## Technologies Used

- Python
- CSV file handling
- Object-oriented programming
- Exception handling

## How to Run the Program

1. Download or clone this repository.
2. Open the project in PyCharm.
3. Make sure Python is installed.
4. Open `main.py`.
5. Run the program.

## Example Usage

When the program is started, the user is presented with a menu of options.

**Example:**

```text
Welcome to Happy Food Restaurant!

1. Display Food Menu
2. Add Food Item
3. Remove Food Item
4. Create Customer Order
5. Add Food to Customer Order
6. View Order
7. Calculate Bill
8. Save Order
9. View Saved Orders
10. Exit

Enter your choice:
```

**Example workflow:**

1. Select option `1` to display the available food menu.
2. Select option `4` to create a customer order.
3. Select option `5` to add food items and quantities to the order.
4. Select option `6` to view the current order.
5. Select option `7` to calculate the total bill.
6. Select option `8` to save the order.
7. Select option `9` to view previously saved orders.

The system also checks user input and handles invalid information, such as incorrect numerical values or negative prices and quantities.

## Author

Developed as part of the B100 assessment.
