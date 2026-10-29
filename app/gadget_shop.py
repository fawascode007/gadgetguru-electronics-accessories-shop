"""GadgetShop catalogue and CSV persistence."""

import csv
from app.models.gadget import Gadget


class GadgetShop:
    """Manages gadget inventory, file I/O, and search."""

    def __init__(self, filename="gadgets.csv"):
        self.filename = filename
        self.gadgets = {}
        self.load_from_csv()

    def load_from_csv(self):
        # TODO: implement
        raise NotImplementedError

    def save_to_csv(self):
        # TODO: implement
        raise NotImplementedError

    def get_gadget(self, code):
        # TODO: implement
        raise NotImplementedError

    def add_gadget(self, gadget):
        # TODO: implement
        raise NotImplementedError

    def update_gadget(self, code, price=None, stock=None):
        # TODO: implement
        raise NotImplementedError

    def get_all_gadgets(self):
        # TODO: implement
        raise NotImplementedError

    def search_by_name(self, query):
        # TODO: implement
        raise NotImplementedError