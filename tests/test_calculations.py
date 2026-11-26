"""Deterministic tests for GadgetGuru models, totals, and CSV persistence."""

import pytest

from app.exceptions.quantity_limit_error import QuantityLimitError
from app.gadget_shop import GadgetShop
from app.models.cart import Cart
from app.models.gadget import Gadget


def test_gadget_validation_and_stock_reduction():
    """Verify Gadget attributes, stock reduction, and out-of-stock status."""
    gadget = Gadget("c01", "20W Fast Charger", "Chargers", 799, 3)
    assert gadget.code == "C01"
    assert gadget.price == 799.00
    assert not gadget.is_out_of_stock()

    gadget.reduce_stock(2)
    assert gadget.stock == 1

    gadget.reduce_stock(1)
    assert gadget.stock == 0
    assert gadget.is_out_of_stock()

    with pytest.raises(QuantityLimitError):
        gadget.reduce_stock(1)


def test_gadget_invalid_price_or_stock_raises():
    """Reject non-positive prices and negative stock values."""
    with pytest.raises(ValueError):
        Gadget("C01", "Charger", "Chargers", 0, 5)

    with pytest.raises(ValueError):
        Gadget("C02", "Charger", "Chargers", -10, 5)

    with pytest.raises(ValueError):
        Gadget("C03", "Charger", "Chargers", 250, -1)


def test_cart_add_increment_remove_and_limits():
    """Verify quantity aggregation, max 3 per product, and removal."""
    cart = Cart()
    earphones = Gadget("A01", "Wired Earphones", "Audio", 399, 25)
    cable = Gadget("K01", "USB-C Cable 1m", "Cables", 249, 30)

    cart.add(earphones, 1)
    cart.add(earphones, 2)  # Total 3 in cart on a single line
    assert len(cart.items) == 1
    assert cart.items["A01"]["quantity"] == 3

    # Exceeding per-order limit of 3 units raises QuantityLimitError
    with pytest.raises(QuantityLimitError):
        cart.add(earphones, 1)

    cart.add(cable, 1)
    assert len(cart.items) == 2

    assert cart.remove("A01") is True
    assert cart.remove("A01") is False
    assert len(cart.items) == 1


def test_cart_exceeding_available_stock_raises():
    """Reject adding more units than currently available in stock."""
    cart = Cart()
    low_stock_item = Gadget("A02", "Bluetooth Earbuds", "Audio", 1999, 2)

    with pytest.raises(QuantityLimitError):
        cart.add(low_stock_item, 3)


def test_subtotal_gst_and_grand_total_rounding():
    """Check subtotal, flat 18% GST, grand total, and 2-decimal rounding."""
    cart = Cart()
    earphones = Gadget("A01", "Wired Earphones", "Audio", 399, 25)
    cable = Gadget("K01", "USB-C Cable 1m", "Cables", 249, 30)

    cart.add(earphones, 2)  # 798.00
    cart.add(cable, 1)      # 249.00

    assert cart.calculate_subtotal() == 1047.00
    assert cart.calculate_gst() == 188.46
    assert cart.calculate_grand_total() == 1235.46

    totals = cart.calculate_totals()
    assert totals == {
        "subtotal": 1047.00,
        "gst": 188.46,
        "grand_total": 1235.46,
    }


def test_shop_csv_load_save_search_and_update(tmp_path):
    """Verify CSV persistence, missing-file fallback, search, and updates."""
    missing_file = tmp_path / "missing.csv"
    empty_shop = GadgetShop(str(missing_file))
    assert empty_shop.get_all_gadgets() == []

    csv_file = tmp_path / "gadgets.csv"
    csv_file.write_text(
        "code,name,category,price,stock\n"
        "C01,20W Fast Charger,Chargers,799,12\n"
        "C02,Wireless Charger Pad,Chargers,1299,0\n"
        "A01,Wired Earphones,Audio,399,25\n",
        encoding="utf-8",
    )

    shop = GadgetShop(str(csv_file))
    matches = shop.search_by_name("charger")
    assert [g.code for g in matches] == ["C01", "C02"]

    shop.update_gadget("C01", price=849.5, stock=8)

    reloaded = GadgetShop(str(csv_file))
    updated = reloaded.get_gadget("C01")
    assert updated is not None
    assert updated.price == 849.50
    assert updated.stock == 8