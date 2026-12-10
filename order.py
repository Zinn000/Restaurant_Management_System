
class Order:
    """
    This class manages customer food orders.
    """

    def __init__(self):
        """Create an empty customer order."""
        self.order_items = []


    def add_item(self, item, quantity=1):
        """Add a food item to the customer order."""

        if not isinstance(quantity, int) or isinstance(quantity, bool):
            raise TypeError("Quantity must be a whole number.")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        if not item.is_available():
            print(f"{item.name} is not available.")
            return

        for order in self.order_items:
            if order["item"] == item:
                order["quantity"] += quantity
                print(f"{quantity} more {item.name} added.")
                return

        self.order_items.append({
            "item": item,
            "quantity": quantity
        })

        print(f"{quantity} {item.name} added to the order.")


    def remove_item(self, item_name):
        """Remove a food item from the customer order."""
        for order in self.order_items:
            if order["item"].name.lower() == item_name.lower():
                self.order_items.remove(order)
                print(f"{item_name} removed from the order.")
                return

        print(f"{item_name} was not found in the order.")

    def calculate_total(self):
        """Calculate the total price of the order."""
        total = 0

        for order in self.order_items:
            item = order["item"]
            quantity = order["quantity"]
            total += item.price * quantity

        return total

    def display_order(self):
        """Display all items in the customer order."""
        if not self.order_items:
            print("The order is empty.")
            return

        print("\n===== CUSTOMER ORDER =====")

        for order in self.order_items:
            item = order["item"]
            quantity = order["quantity"]
            subtotal = item.price * quantity

            print(
                f"{item.name} x {quantity} "
                f"- €{subtotal:.2f}"
            )

        print("--------------------------")
        print(f"Total bill: €{self.calculate_total():.2f}")

    def clear_order(self):
        """Remove all items from the customer order."""
        self.order_items.clear()
        print("The customer order has been cleared.")
