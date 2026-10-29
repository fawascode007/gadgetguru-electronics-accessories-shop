# Milestone 1

# Electronics Accessories Shop System

## Problem statement

A shop near the campus gate sells phone accessories to students. Bills are added up on a calculator, 18% GST is often applied wrongly, and popular items are bought in large numbers by a few customers, leaving none for everyone else.

The shopkeeper wants a simple program that runs on the counter computer. It has two kinds of users:

- **Staff** keep the product list up to date, check stock and see the day's sales.
- **Customers** browse the products, add them to a cart, place an order and get a bill.

Your job is to build this program as a console application in Python. It should be easy for a first-time user to operate, it should never crash on a wrong key press, and the product list should be saved so that changes are still there when the program is opened again.

The program is called **GadgetGuru**.

## Functional requirements

This is a 4-hour project. There are 11 requirements. The 9 marked Must are needed to pass; the 2 marked Should separate a good submission from an average one.

### Main menu and access

| ID | Requirement | Priority |
| --- | --- | --- |
| **FR1** | Show a main menu with Staff, Customer and Exit. Keep showing it until the user picks Exit. | Must |
| **FR2** | Ask staff for a password (use **admin123**) before showing the staff menu. One attempt is enough: a wrong password returns to the main menu. | Must |

### Staff features

| ID | Requirement | Priority |
| --- | --- | --- |
| **FR3** | Add a product with an item code, name, category (Chargers, Audio, Storage, Cables), price and stock. Item codes must be unique, price must be above zero and stock cannot be negative. | Must |
| **FR4** | Update the price or stock of an existing product, found by its item code. | Must |
| **FR5** | View the full product list, with items that have zero stock shown as "Out of stock". Grouping by category is not required. | Must |

### Customer features

| ID | Requirement | Priority |
| --- | --- | --- |
| **FR6** | Search the product list by name. The search ignores case and matches part of a name, so "charger" finds "20W Fast Charger" and "Wireless Charger Pad". | Must |
| **FR7** | Add an item to the cart with a quantity. The quantity cannot be more than the stock. Adding the same item again increases its quantity instead of creating a second line. A customer may buy **at most 3 units of any one product per order**, counting what is already in the cart. | Must |
| **FR8** | View the cart with its subtotal, and remove an item from it. Changing the quantity of a line is not required. | Should |
| **FR9** | Place the order: give it a running order number, reduce stock for each product, and print a bill with each line, the subtotal, a flat 18% GST and the grand total. Order numbers start at 1001 each time the program runs (they do not need to be saved). Round every money amount to 2 decimals. | Must |

### Data and robustness

| ID | Requirement | Priority |
| --- | --- | --- |
| **FR10** | Load the product list from gadgets.csv when the program starts, and save it after every change, including the stock reduction when an order is placed. If the file is missing, start with an empty list and tell the user. | Must |
| **FR11** | Never crash on bad input. Letters where a number is expected, a menu option that does not exist, or a blank entry should show a clear message and ask again. | Should |

## Technical requirements

The program must use plain Python 3 and the standard library only. No third-party packages, databases or GUI.

**Classes.** At minimum:

- **Gadget** holds the code, name, category, price and stock, with a method to reduce stock.
- **Cart** holds the chosen items and quantities, with methods to add, remove and calculate totals.
- **GadgetShop** holds the product list and does the loading, saving and searching.

Students may add more classes if they can explain why.

**Functions.** Every menu option calls its own function or method. The main loop should read like a list of choices, not a long block of logic.

**Files.** Use one file: gadgets.csv for the product list. Placed orders are not saved to a file in this version. Students may use the csv module or read and split lines themselves.

**Exceptions.** Handle ValueError for number input and FileNotFoundError for missing files. Define one custom exception, QuantityLimitError, raise it when a quantity exceeds stock **or** the per-order limit of 3 units of one product, and catch it in the customer flow.

**Code quality.** Meaningful names, no repeated blocks of code, and a short comment above each function saying what it does. The code may sit in one file or be split into a few files.

**Version control.** Keep the project in a GitHub repository and make a commit when you finish, with a message that says what changed.

**Not required in this version.** Password retries, removing items from the list, a low-stock list, a sales summary, an orders file and changing cart quantities. Keep to the requirements above so the project fits in about 4 hours.

## Data files and sample run

The file layouts below are fixed so every submission can be tested with the same data. The console screens are a guide only; students can word them their own way.

**gadgets.csv** (one row per item)

```
code,name,category,price,stock
C01,20W Fast Charger,Chargers,799,12
C02,Wireless Charger Pad,Chargers,1299,0
A01,Wired Earphones,Audio,399,25
A02,Bluetooth Earbuds,Audio,1999,4
S01,64GB Pen Drive,Storage,450,18
K01,USB-C Cable 1m,Cables,249,30
```

**Sample customer session**

```
===== GadgetGuru =====
1. Staff
2. Customer
3. Exit
Enter choice: 2

--- Customer Menu ---
1. View menu   2. Search   3. Add to cart
4. View cart   5. Place order   6. Back
Enter choice: 3
Item code: A01
Quantity: 5
Sorry, you can buy at most 3 of one product per order.

Enter choice: 3
Item code: A01
Quantity: two
Please enter a whole number.
Quantity: 2
Added 2 x Wired Earphones to your cart.
(1 x USB-C Cable 1m is added the same way.)

Enter choice: 5

------ GadgetGuru Bill ------
Order No: 1001
Wired Earphones        2 x 399.00      798.00
USB-C Cable 1m         1 x 249.00      249.00
----------------------------------------------
Subtotal                               1047.00
GST (18%)                               188.46
----------------------------------------------
Grand Total                            1235.46
----------------------------------------------
Thank you! Collect at counter.
```
