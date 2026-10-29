# GadgetGuru - Electronics Accessories Shop System

GadgetGuru is a modular Python 3 console application designed for campus store counter computers selling phone and electronics accessories to students. It provides clean, separated workflows for **Staff** (inventory management) and **Customers** (browsing, shopping cart, per-order limits, and checkout with 18% flat GST), backed by a persistent CSV storage engine.

---

## Architecture & Project Structure

The project follows clean Object-Oriented Programming (OOP) and Single Responsibility principles, maintaining one class per file:

```text
gadgetguru-electronics-accessories-shop-system-fastapi/
│
├── app/
│   ├── exceptions/
│   │   ├── __init__.py
│   │   └── quantity_limit_error.py      # Custom QuantityLimitError exception
│   ├── models/
│   │   ├── __init__.py
│   │   ├── gadget.py                    # Gadget entity (attributes, validation, reduce_stock)
│   │   └── cart.py                      # Cart entity (item aggregation, totals, 18% GST, limits)
│   ├── gadget_shop.py                   # GadgetShop catalogue & CSV persistence manager
│   ├── shop.py                          # Shop module alias for GadgetShop
│   ├── ui.py                            # Reusable input helpers, CLI menus & screen flows
│   └── main.py                          # Application entry point
│
├── tests/
│   └── test_calculations.py             # Deterministic tests (subtotal, 18% GST, totals, rounding)
│
├── gadgets.csv                          # Persistent CSV data storage for electronics products
├── requirements.txt                     # Test dependencies (pytest)
├── start.sh                             # Shell execution script
└── README.md
```

---

## Behind the Scenes: How It Works

### 1. Console UI & Interaction Flow

The console interface operates on a stateful, non-terminating interaction loop:

- **State & Session Isolation**:
  When the application starts, `main_menu()` instantiates a `Cart` object and an order counter dictionary `{"order_no": 1001}`. These remain persistent throughout the session so customers can browse, view cart, and place orders across multiple customer menu visits. Order numbers start at 1001 each time the program runs.
- **Hierarchical Routing**:
  - **Main Menu**: Routes to either Staff Flow, Customer Flow, or exits cleanly.
  - **Staff Flow**: Protected by password authentication (`admin123`). If incorrect, the user is immediately routed back to the main menu without retries (FR2).
  - **Customer Flow**: Exposes menu actions (`1. View menu`, `2. Search`, `3. Add to cart`, `4. View cart`, `5. Place order`, `6. Back`).
- **Input Validation & Crash Prevention (FR11)**:
  Instead of wrapping raw `input()` in fragmented `try...except` blocks across menus, the UI utilizes reusable input validation loops:
  - `prompt_int(msg, min_val)`: Traps `ValueError` when non-numeric input is supplied, displays `"Please enter a whole number."`, and re-prompts until valid.
  - `prompt_float(msg)`: Traps `ValueError`, validates positive price values, and re-prompts on errors.
  - `prompt_yes_no(msg)`: Validates that answers are strictly `'y'` or `'n'` (case-insensitive); re-prompts on any other entry.
  - `prompt_str(msg)`: Prevents empty or whitespace-only submissions.
  - `KeyboardInterrupt` / `EOFError`: Caught gracefully at the entry point to exit cleanly without dumping stack traces.

---

### 2. Business Logic & Domain Models

- **`Gadget` (`app/models/gadget.py`)**:
  - Represents an inventory item (`code`, `name`, `category`, `price`, `stock`).
  - Enforces domain constraints: item price must be $> 0$ and stock must be $\ge 0$.
  - Implements `reduce_stock(quantity)`: verifies sufficient stock is available; if not, raises `QuantityLimitError`.
  - Implements `is_out_of_stock()`: returns whether stock is $\le 0$.
- **`Cart` (`app/models/cart.py`)**:
  - Stores items internally as `{code: {"gadget": Gadget, "quantity": int}}`.
  - Adding the same item repeatedly increments the quantity of that existing line rather than duplicating lines.
  - Enforces the per-order restriction: **a customer may buy at most 3 units of any one product per order**, counting what is already in the cart (FR7).
  - Checks available stock before adding: cannot add more than current stock.
  - Calculates subtotal (`sum(price * quantity)`), flat 18% GST (`round(subtotal * 0.18, 2)`), and grand total (`round(subtotal + gst, 2)`), with rounding strictly capped at 2 decimal places.
- **`QuantityLimitError` (`app/exceptions/quantity_limit_error.py`)**:
  - Custom domain exception raised when a requested quantity exceeds stock **or** exceeds the per-order limit of 3 units.
  - Caught in `customer_add()` and `customer_order()` in `ui.py` to notify the user with a friendly warning rather than crashing.

---

### 3. Data Persistence & File Handling Logic

GadgetGuru persists its catalogue to `gadgets.csv` in the root project directory:

```csv
code,name,category,price,stock
C01,20W Fast Charger,Chargers,799,12
C02,Wireless Charger Pad,Chargers,1299,0
A01,Wired Earphones,Audio,399,25
A02,Bluetooth Earbuds,Audio,1999,4
S01,64GB Pen Drive,Storage,450,18
K01,USB-C Cable 1m,Cables,249,30
```

#### File Loading Flow (`load_from_csv`):
1. On startup, `GadgetShop.__init__()` invokes `self.load_from_csv()`.
2. Attempts to open `gadgets.csv` using `csv.DictReader` with UTF-8 encoding.
3. If `gadgets.csv` is missing, Python raises `FileNotFoundError`. The exception is caught, the shop starts with an empty dictionary `{}` without crashing, and a warning is printed to the user.
4. Each row is converted into a `Gadget` instance and cached in `self.gadgets` dictionary keyed by uppercase item code for $O(1)$ lookups.

#### File Saving Flow (`save_to_csv`):
Persistence is executed **immediately after every state-changing event**:
1. **Adding a Product**: Saved as soon as staff completes the `Add Product` form.
2. **Updating a Product**: Saved immediately after new price or stock is set.
3. **Placing an Order**: When customer checks out:
   - In-memory stock is verified for all items in the cart.
   - `gadget.reduce_stock(qty)` decreases the inventory count.
   - `shop.save_to_csv()` rewrites the updated stock counts to `gadgets.csv`.
   - The formatted receipt with 18% GST is printed, and the cart is emptied.
- **File Safety**: Uses the Python context manager `with open(..., mode="w", newline="", encoding="utf-8") as f:` to guarantee proper file closing and descriptor flushing even if an unexpected interruption occurs.

---

## How to Run

From the project root directory:

```bash
python -m app.main
```

Or execute via the startup script:

```bash
./start.sh
```

---

## How to Test

Deterministic calculation scenarios (line totals, cart subtotal, 18% GST calculation, grand total, currency rounding, repeated item additions, item removals, stock reductions, and quantity limit constraints) are verified via `pytest`:

```bash
pytest
```
