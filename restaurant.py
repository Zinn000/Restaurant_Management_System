

import csv
import os
from datetime import datetime
from menu import Menu
from order import Order


class Restaurant:
    """
    This class manages the restaurant system.
    """

    def __init__(self, name):
        """Create a restaurant with a name, menu and order."""
        self.name = name
        self.menu = Menu()
        self.current_order = Order()

    def add_food_item(self, item):
        """Add a food item to the restaurant menu."""
        self.menu.add_item(item)

    def remove_food_item(self, name):
        """Remove a food item from the restaurant menu."""
        self.menu.remove_item(name)

    def display_menu(self):
        """Display the restaurant menu."""
        print(f"\nWelcome to {self.name}")
        self.menu.display_menu()

    def create_order(self):
        """Create a new customer order."""
        self.current_order = Order()
        print("A new customer order has been created.")


    def add_to_order(self, item_name, quantity):
        """Add a food item to the current order."""

        item = self.menu.find_item(item_name)

        if item is None:
            print(f"{item_name} is not on the menu.")
            return

        try:
            self.current_order.add_item(item, quantity)

        except (ValueError, TypeError) as error:
            print(f"Error: {error}")


    def display_order(self):
        """Display the current customer order."""
        self.current_order.display_order()

    def calculate_bill(self):
        """Calculate the customer's total bill."""
        return self.current_order.calculate_total()


    def save_order(self, filename="orders.csv"):
        """Save the current customer order to a CSV file."""

        if not self.current_order.order_items:
            print("There is no order to save.")
            return

        order_id = datetime.now().strftime("%Y%m%d%H%M%S")

        file_exists = os.path.exists(filename)

        with open(filename, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            if not file_exists or os.path.getsize(filename) == 0:
                writer.writerow([
                    "Order ID",
                    "Restaurant",
                    "Food Item",
                    "Quantity",
                    "Unit Price",
                    "Subtotal",
                    "Total"
                ])

            total = self.calculate_bill()

            for order in self.current_order.order_items:
                item = order["item"]
                quantity = order["quantity"]
                subtotal = item.price * quantity

                writer.writerow([
                    order_id,
                    self.name,
                    item.name,
                    quantity,
                    item.price,
                    subtotal,
                    total
                ])

        print("Customer order saved successfully.")

    def view_saved_orders(self, filename="orders.csv"):
        """Read and display previously saved customer orders."""

        try:
            with open(filename, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                orders = list(reader)

                if not orders:
                    print("There are no saved orders.")
                    return

                print("\n===== SAVED CUSTOMER ORDERS =====")

                for order in orders:
                    print(
                        f"Order ID: {order['Order ID']} | "
                        f"Food: {order['Food Item']} | "
                        f"Quantity: {order['Quantity']} | "
                        f"Subtotal: €{float(order['Subtotal']):.2f}"
                    )

        except FileNotFoundError:
            print("No saved orders file was found.")
