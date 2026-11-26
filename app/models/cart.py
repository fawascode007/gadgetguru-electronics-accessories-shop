"""Cart model managing customer chosen items and totals."""

from app.exceptions.quantity_limit_error import QuantityLimitError

MAX_PER_PRODUCT = 3
GST_RATE = 0.18


class Cart:
    """Manages chosen items, quantities, and bill calculations."""

    # Initialize an empty cart keyed by item code.
    def __init__(self):
        self.items = {}

    # Add a gadget with quantity while enforcing stock and per-order limits.
    def add(self, gadget, quantity):
        qty = int(quantity)
        if qty <= 0:
            raise ValueError("Quantity must be greater than zero.")

        code = gadget.code.strip().upper()
        current_qty = self.items[code]["quantity"] if code in self.items else 0
        new_qty = current_qty + qty

        if new_qty > MAX_PER_PRODUCT:
            raise QuantityLimitError(
                f"Sorry, you can buy at most {MAX_PER_PRODUCT} of one product per order."
            )

        if new_qty > gadget.stock:
            raise QuantityLimitError(
                f"Only {gadget.stock} unit(s) of {gadget.name} available in stock."
            )

        self.items[code] = {
            "gadget": gadget,
            "quantity": new_qty,
        }

    # Remove an item by code from the cart; return True if removed.
    def remove(self, code):
        clean_code = str(code).strip().upper()
        if clean_code in self.items:
            del self.items[clean_code]
            return True
        return False

    # Calculate the cart subtotal rounded to 2 decimal places.
    def calculate_subtotal(self):
        subtotal = sum(
            entry["gadget"].price * entry["quantity"]
            for entry in self.items.values()
        )
        return round(subtotal, 2)

    # Calculate flat 18% GST rounded to 2 decimal places.
    def calculate_gst(self, subtotal=None):
        base_subtotal = self.calculate_subtotal() if subtotal is None else round(float(subtotal), 2)
        return round(base_subtotal * GST_RATE, 2)

    # Calculate grand total (subtotal + GST) rounded to 2 decimal places.
    def calculate_grand_total(self, subtotal=None, gst=None):
        base_subtotal = self.calculate_subtotal() if subtotal is None else round(float(subtotal), 2)
        base_gst = self.calculate_gst(base_subtotal) if gst is None else round(float(gst), 2)
        return round(base_subtotal + base_gst, 2)

    # Return a dictionary with subtotal, gst, and grand_total.
    def calculate_totals(self):
        subtotal = self.calculate_subtotal()
        gst = self.calculate_gst(subtotal)
        grand_total = self.calculate_grand_total(subtotal, gst)
        return {
            "subtotal": subtotal,
            "gst": gst,
            "grand_total": grand_total,
        }

    # Return True if the cart contains no items.
    def is_empty(self):
        return len(self.items) == 0

    # Clear all items from the cart.
    def clear(self):
        self.items.clear()