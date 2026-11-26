"""GadgetShop catalogue and CSV persistence."""

import csv
from app.models.gadget import Gadget


class GadgetShop:
    """Manages gadget inventory, file I/O, and search."""

    # Initialize the shop with a CSV file path and load existing gadgets.
    def __init__(self, filename="gadgets.csv"):
        self.filename = filename
        self.gadgets = {}
        self.load_from_csv()

    # Load gadgets from CSV; start empty and inform the user if missing.
    def load_from_csv(self):
        self.gadgets = {}
        try:
            with open(self.filename, mode="r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if not row or not row.get("code"):
                        continue
                    gadget = Gadget(
                        code=row["code"],
                        name=row["name"],
                        category=row["category"],
                        price=row["price"],
                        stock=row["stock"],
                    )
                    self.gadgets[gadget.code] = gadget
        except FileNotFoundError:
            self.gadgets = {}
            print(f"Notice: '{self.filename}' not found. Starting with an empty product list.")

    # Save current gadgets to the CSV file.
    def save_to_csv(self):
        fieldnames = ["code", "name", "category", "price", "stock"]
        with open(self.filename, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for gadget in self.gadgets.values():
                writer.writerow(
                    {
                        "code": gadget.code,
                        "name": gadget.name,
                        "category": gadget.category,
                        "price": gadget.price,
                        "stock": gadget.stock,
                    }
                )

    # Retrieve a single gadget by item code (case-insensitive).
    def get_gadget(self, code):
        clean_code = str(code).strip().upper()
        return self.gadgets.get(clean_code)

    # Add a new gadget if its item code is unique, then save to CSV.
    def add_gadget(self, gadget):
        clean_code = gadget.code.strip().upper()
        if clean_code in self.gadgets:
            raise ValueError(f"Item code '{clean_code}' already exists.")
        self.gadgets[clean_code] = gadget
        self.save_to_csv()

    # Update price and/or stock of an existing gadget by item code, then save.
    def update_gadget(self, code, price=None, stock=None):
        gadget = self.get_gadget(code)
        if gadget is None:
            raise KeyError(f"Product with code '{str(code).strip().upper()}' not found.")

        if price is not None:
            new_price = round(float(price), 2)
            if new_price <= 0:
                raise ValueError("Price must be greater than zero.")
            gadget.price = new_price

        if stock is not None:
            new_stock = int(stock)
            if new_stock < 0:
                raise ValueError("Stock cannot be negative.")
            gadget.stock = new_stock

        self.save_to_csv()
        return gadget

    # Return all gadgets as a list.
    def get_all_gadgets(self):
        return list(self.gadgets.values())

    # Search gadgets by partial name match, ignoring case.
    def search_by_name(self, query):
        clean_query = str(query).strip().lower()
        if not clean_query:
            return []
        return [
            gadget
            for gadget in self.gadgets.values()
            if clean_query in gadget.name.lower()
        ]