"""GadgetGuru console UI and menu flows."""

from app.exceptions.quantity_limit_error import QuantityLimitError
from app.models.cart import Cart
from app.models.gadget import Gadget
from app.gadget_shop import GadgetShop


# --- Input Helper Functions (FR11) ---

def prompt_str(msg):
    # TODO: implement
    raise NotImplementedError

def prompt_int(msg, min_val=None):
    # TODO: implement
    raise NotImplementedError

def prompt_float(msg):
    # TODO: implement
    raise NotImplementedError

def prompt_yes_no(msg):
    # TODO: implement
    raise NotImplementedError

def display_gadgets(gadgets):
    # TODO: implement
    raise NotImplementedError

# --- Staff Flow (FR2, FR3, FR4, FR5) ---

def staff_view(shop):
    # TODO: implement
    raise NotImplementedError

def staff_add(shop):
    # TODO: implement
    raise NotImplementedError

def staff_update(shop):
    # TODO: implement
    raise NotImplementedError

def staff_menu(shop):
    """Display staff options and route choices."""
    while True:
        print("\n--- Staff Menu ---")
        print("1. View products")
        print("2. Add product")
        print("3. Update product")
        print("4. Back")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            staff_view(shop)
        elif choice == "2":
            staff_add(shop)
        elif choice == "3":
            staff_update(shop)
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please choose 1-4.")

# --- Customer Flow (FR6, FR7, FR8, FR9) ---

def customer_view(shop):
    # TODO: implement
    raise NotImplementedError

def customer_search(shop):
    # TODO: implement
    raise NotImplementedError

def customer_add(shop, cart):
    # TODO: implement
    raise NotImplementedError

def customer_cart(cart):
    # TODO: implement
    raise NotImplementedError

def customer_order(shop, cart, state):
    # TODO: implement
    raise NotImplementedError

def customer_menu(shop, cart, state):
    """Display customer menu and route choices."""
    while True:
        print("\n--- Customer Menu ---")
        print("1. View menu   2. Search   3. Add to cart")
        print("4. View cart   5. Place order   6. Back")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            customer_view(shop)
        elif choice == "2":
            customer_search(shop)
        elif choice == "3":
            customer_add(shop, cart)
        elif choice == "4":
            customer_cart(cart)
        elif choice == "5":
            customer_order(shop, cart, state)
        elif choice == "6":
            break
        else:
            print("Invalid choice. Please choose 1-6.")

# --- Main Menu Flow (FR1) ---

def main_menu(shop):
    """Display main menu for Staff, Customer, and Exit."""
    cart = Cart()
    state = {"order_no": 1001}
 
    while True:
        print("\n===== GadgetGuru =====")
        print("1. Staff\n2. Customer\n3. Exit")
        try:
            choice = input("Enter choice: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting GadgetGuru. Goodbye!")
            break
 
        if choice == "1":
            password = input("Enter staff password: ").strip()
            if password == "admin123":
                staff_menu(shop)
            else:
                print("Incorrect password. Returning to main menu.")
        elif choice == "2":
            customer_menu(shop, cart, state)
        elif choice == "3":
            print("Thank you for using GadgetGuru. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")