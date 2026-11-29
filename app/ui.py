"""GadgetGuru console UI and menu flows."""

from app.exceptions.quantity_limit_error import QuantityLimitError
from app.models.cart import Cart
from app.models.gadget import Gadget
from app.gadget_shop import GadgetShop


# --- Input Helper Functions (FR11) ---

# Prompt for a non-empty string input.
def prompt_str(msg):
    while True:
        value = input(msg).strip()
        if value:
            return value
        print("Input cannot be blank. Please try again.")


# Prompt for a whole number with optional minimum bound.
def prompt_int(msg, min_val=None):
    while True:
        raw = input(msg).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if min_val is not None and value < min_val:
            print(f"Please enter a number greater than or equal to {min_val}.")
            continue

        return value


# Prompt for a positive decimal number (for prices).
def prompt_float(msg, min_val=0.01):
    while True:
        raw = input(msg).strip()
        try:
            value = float(raw)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if min_val is not None and value < min_val:
            print(f"Please enter a number greater than 0.")
            continue

        return round(value, 2)


# Prompt for a yes/no confirmation ('y' or 'n').
def prompt_yes_no(msg):
    while True:
        choice = input(msg).strip().lower()
        if choice in ("y", "yes"):
            return True
        if choice in ("n", "no"):
            return False
        print("Please enter 'y' or 'n'.")


# Display a list of gadgets in a clean tabular format.
def display_gadgets(gadgets):
    if not gadgets:
        print("No products available.")
        return

    print(f"{'Code':<6} {'Name':<24} {'Category':<12} {'Price':>10} {'Stock':>14}")
    print("-" * 70)
    for gadget in gadgets:
        stock_label = "Out of stock" if gadget.is_out_of_stock() else str(gadget.stock)
        print(
            f"{gadget.code:<6} {gadget.name:<24} {gadget.category:<12} "
            f"{gadget.price:>10.2f} {stock_label:>14}"
        )


# --- Staff Flow (FR2, FR3, FR4, FR5) ---

# Display the full product list for staff.
def staff_view(shop):
    print("\n--- All Products ---")
    display_gadgets(shop.get_all_gadgets())


# Add a new gadget product and save to CSV.
def staff_add(shop):
    print("\n--- Add Product ---")
    while True:
        code = prompt_str("Item code: ").upper()
        if shop.get_gadget(code) is not None:
            print(f"Item code '{code}' already exists. Please enter a unique code.")
        else:
            break

    name = prompt_str("Product name: ")
    category = prompt_str("Category (Chargers, Audio, Storage, Cables): ")
    price = prompt_float("Price: ", min_val=0.01)
    stock = prompt_int("Stock quantity: ", min_val=0)

    try:
        gadget = Gadget(code=code, name=name, category=category, price=price, stock=stock)
        shop.add_gadget(gadget)
        print(f"Added '{gadget.name}' ({gadget.code}) and saved to {shop.filename}.")
    except ValueError as exc:
        print(f"Could not add product: {exc}")


# Update price and/or stock of an existing product by item code.
def staff_update(shop):
    print("\n--- Update Product ---")
    code = prompt_str("Item code to update: ").upper()
    gadget = shop.get_gadget(code)
    if gadget is None:
        print(f"No product found with item code '{code}'.")
        return

    print(f"Selected: {gadget.code} - {gadget.name} | Price: {gadget.price:.2f} | Stock: {gadget.stock}")

    new_price = None
    if prompt_yes_no("Update price? (y/n): "):
        new_price = prompt_float("New price: ", min_val=0.01)

    new_stock = None
    if prompt_yes_no("Update stock? (y/n): "):
        new_stock = prompt_int("New stock: ", min_val=0)

    if new_price is None and new_stock is None:
        print("No changes made.")
        return

    try:
        shop.update_gadget(code, price=new_price, stock=new_stock)
        print(f"Updated '{gadget.name}' ({gadget.code}) and saved to {shop.filename}.")
    except (KeyError, ValueError) as exc:
        print(f"Update failed: {exc}")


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

# Display all available gadgets for customers.
def customer_view(shop):
    print("\n--- Available Products ---")
    display_gadgets(shop.get_all_gadgets())


# Search products by partial case-insensitive name match.
def customer_search(shop):
    query = prompt_str("Search product name: ")
    matches = shop.search_by_name(query)
    if not matches:
        print(f"No products matching '{query}'.")
        return

    print(f"\n--- Search Results for '{query}' ---")
    display_gadgets(matches)


# Add a product to the customer's cart while enforcing limits.
def customer_add(shop, cart):
    code = prompt_str("Item code: ").upper()
    gadget = shop.get_gadget(code)
    if gadget is None:
        print(f"Product with code '{code}' not found.")
        return

    if gadget.is_out_of_stock():
        print(f"Sorry, '{gadget.name}' is currently out of stock.")
        return

    quantity = prompt_int("Quantity: ", min_val=1)
    try:
        cart.add(gadget, quantity)
        print(f"Added {quantity} x {gadget.name} to your cart.")
    except QuantityLimitError as exc:
        print(exc)
    except ValueError as exc:
        print(exc)


# View cart contents with subtotal and optionally remove an item.
def customer_cart(cart):
    if cart.is_empty():
        print("\nYour cart is empty.")
        return

    print("\n--- Your Cart ---")
    print(f"{'Code':<6} {'Item':<24} {'Qty':>4} {'Unit':>8} {'Line Total':>11}")
    print("-" * 57)
    for entry in cart.items.values():
        gadget = entry["gadget"]
        qty = entry["quantity"]
        line_total = round(gadget.price * qty, 2)
        print(
            f"{gadget.code:<6} {gadget.name:<24} {qty:>4} "
            f"{gadget.price:>8.2f} {line_total:>11.2f}"
        )

    subtotal = cart.calculate_subtotal()
    print("-" * 57)
    print(f"{'Subtotal':<44} {subtotal:>11.2f}")

    if prompt_yes_no("Remove an item from cart? (y/n): "):
        code = prompt_str("Enter item code to remove: ").upper()
        if cart.remove(code):
            print(f"Removed item '{code}' from cart.")
        else:
            print(f"Item '{code}' is not in your cart.")


# Place order, reduce stock, save CSV, and print itemized bill with 18% GST.
def customer_order(shop, cart, state):
    if cart.is_empty():
        print("Your cart is empty. Add items before placing an order.")
        return

    # Verify stock for all cart items before deducting anything.
    for entry in cart.items.values():
        gadget = entry["gadget"]
        qty = entry["quantity"]
        current_in_shop = shop.get_gadget(gadget.code)
        if current_in_shop is None or qty > current_in_shop.stock:
            available = current_in_shop.stock if current_in_shop else 0
            print(
                f"Cannot place order: only {available} unit(s) of '{gadget.name}' available."
            )
            return

    totals = cart.calculate_totals()
    order_no = state["order_no"]

    try:
        for entry in cart.items.values():
            entry["gadget"].reduce_stock(entry["quantity"])
        shop.save_to_csv()
    except QuantityLimitError as exc:
        print(f"Order could not be completed: {exc}")
        return

    print("\n------ GadgetGuru Bill ------")
    print(f"Order No: {order_no}")
    for entry in cart.items.values():
        gadget = entry["gadget"]
        qty = entry["quantity"]
        line_total = round(gadget.price * qty, 2)
        print(f"{gadget.name:<22} {qty} x {gadget.price:>6.2f} {line_total:>10.2f}")
    print("-" * 46)
    print(f"{'Subtotal':<34} {totals['subtotal']:>11.2f}")
    print(f"{'GST (18%)':<34} {totals['gst']:>11.2f}")
    print("-" * 46)
    print(f"{'Grand Total':<34} {totals['grand_total']:>11.2f}")
    print("-" * 46)
    print("Thank you! Collect at counter.")

    state["order_no"] = order_no + 1
    cart.clear()


# Display customer options and route choices until the customer goes back.
def customer_menu(shop, cart, state):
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