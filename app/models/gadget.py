"""Gadget model representing electronic accessories."""

from app.exceptions.quantity_limit_error import QuantityLimitError


class Gadget:
    """Holds gadget details and handles stock reduction."""

    # Initialize and validate gadget attributes.
    def __init__(self, code, name, category, price, stock):
        clean_code = str(code).strip().upper()
        clean_name = str(name).strip()
        clean_category = str(category).strip()

        if not clean_code:
            raise ValueError("Item code cannot be empty.")
        if not clean_name:
            raise ValueError("Product name cannot be empty.")
        if not clean_category:
            raise ValueError("Category cannot be empty.")

        numeric_price = round(float(price), 2)
        if numeric_price <= 0:
            raise ValueError("Price must be greater than zero.")

        numeric_stock = int(stock)
        if numeric_stock < 0:
            raise ValueError("Stock cannot be negative.")

        self.code = clean_code
        self.name = clean_name
        self.category = clean_category
        self.price = numeric_price
        self.stock = numeric_stock

    # Reduce stock by quantity if sufficient inventory exists.
    def reduce_stock(self, quantity):
        qty = int(quantity)
        if qty <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if qty > self.stock:
            raise QuantityLimitError(
                f"Only {self.stock} unit(s) of {self.name} available in stock."
            )
        self.stock -= qty

    # Return True when no stock remains for this gadget.
    def is_out_of_stock(self):
        return self.stock <= 0