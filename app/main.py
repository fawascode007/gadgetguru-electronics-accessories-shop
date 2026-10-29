"""GadgetGuru - Electronics Accessories Shop System entry point."""

import sys
from app.gadget_shop import GadgetShop
from app.ui import main_menu


def main():
    """Start the GadgetGuru console application."""
    shop = GadgetShop("gadgets.csv")
    try:
        main_menu(shop)
    except (KeyboardInterrupt, EOFError):
        print("\nGadgetGuru session ended.")
        sys.exit(0)


if __name__ == "__main__":
    main()
