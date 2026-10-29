"""Cart model managing customer chosen items and totals."""

from app.exceptions.quantity_limit_error import QuantityLimitError


class Cart:
    """Manages chosen items, quantities, and bill calculations."""

    def __init__(self):
                self.items = {}

    def add(self, gadget, quantity):
        # TODO: implement
        raise NotImplementedError

    def remove(self, code):
        # TODO: implement
        raise NotImplementedError

    def calculate_subtotal(self):
        # TODO: implement
        raise NotImplementedError

    def calculate_gst(self, subtotal=None):
        # TODO: implement
        raise NotImplementedError

    def calculate_grand_total(self, subtotal=None, gst=None):
        # TODO: implement
        raise NotImplementedError

    def calculate_totals(self):
        # TODO: implement
        raise NotImplementedError

    def is_empty(self):
        # TODO: implement
        raise NotImplementedError

    def clear(self):
        # TODO: implement
        raise NotImplementedError