
from menu_item import MenuItem


class Menu:
    """
    This class manages the restaurant food menu.
    """

    def __init__(self):
        """Create an empty restaurant menu."""
        self.items = []

    def add_item(self, item):
        """Add a new food item to the menu."""
        if not isinstance(item, MenuItem):
            raise TypeError("Only MenuItem objects can be added.")

        self.items.append(item)
        print(f"{item.name} has been added to the menu.")

    def remove_item(self, name):
        """Remove a food item using its name."""
        for item in self.items:
            if item.name.lower() == name.lower():
                self.items.remove(item)
                print(f"{name} has been removed from the menu.")
                return

        print(f"{name} was not found on the menu.")

    def display_menu(self):
        """Display all food items."""
        if not self.items:
            print("The menu is currently empty.")
            return

        print("\n===== RESTAURANT MENU =====")

        for item in self.items:
            if item.is_available():
                print(item.get_details())
            else:
                print(f"{item.name} is currently unavailable.")

    def find_item(self, name):
        """Search for a food item by name."""
        for item in self.items:
            if item.name.lower() == name.lower():
                return item

        return None

    def count_items(self):
        """Return the total number of food items."""
        return len(self.items)
