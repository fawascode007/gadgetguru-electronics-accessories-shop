"""Gadget model representing electronic accessories."""

from app.exceptions.quantity_limit_error import QuantityLimitError


class Gadget:
    """Holds gadget details and handles stock reduction."""

    def __init__(self, code, name, category, price, stock):
        # TODO: implement
        raise NotImplementedError

    def reduce_stock(self, quantity):
        # TODO: implement
        raise NotImplementedError

    def is_out_of_stock(self):
        # TODO: implement
        raise NotImplementedError