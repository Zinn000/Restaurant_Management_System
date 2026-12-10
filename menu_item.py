
class MenuItem:
    """
    This class stores information about a restaurant menu item.
    """


    def __init__(self, name, price, category):
        """Create a new menu item."""

        if not isinstance(price, (int, float)):
            raise TypeError("Price must be a number.")

        if price <= 0:
            raise ValueError("Price must be greater than zero.")

        self.name = name
        self.price = price
        self.category = category
        self.available = True


    def get_details(self):
        """Return information about the menu item."""
        return (
            f"Name: {self.name}, "
            f"Price: €{self.price:.2f}, "
            f"Category: {self.category}"
        )


    def update_price(self, new_price):
        """Change the price of the menu item."""

        if not isinstance(new_price, (int, float)):
            raise TypeError("Price must be a number.")

        if new_price <= 0:
            raise ValueError("Price must be greater than zero.")

        self.price = new_price


    def set_availability(self, status):
        """Change the availability of the menu item."""
        self.available = status

    def is_available(self):
        """Check whether the item is available."""
        return self.available
