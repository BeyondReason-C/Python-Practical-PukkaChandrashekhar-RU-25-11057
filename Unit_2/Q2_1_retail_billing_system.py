# Name      : Pukka Chandrashekhar
# Roll No.  : RU-25-11057 (ERP ID)
# Unit      : Unit 2 - Python Collections, Modules & Functions
# Question  : 2.1 - Modular Retail Inventory & Billing System
"""
Main driver for the retail billing system.
  * custom module  : billing_utils (same folder)
  * standard libs  : math, datetime
  * collections    : nested dict (inventory), list (cart), set (categories / promos)
"""

import math
from datetime import datetime

import billing_utils as bu

# inventory: code -> {name, price, stock, category}
inventory = {
    "G101": {"name": "Basmati Rice 5kg", "price": 520.00, "stock": 25, "category": "Grocery"},
    "G102": {"name": "Sunflower Oil 1L", "price": 165.50, "stock": 40, "category": "Grocery"},
    "S201": {"name": "Notebook (Pack of 5)", "price": 240.00, "stock": 60, "category": "Stationery"},
    "S202": {"name": "Gel Pen Box", "price": 120.00, "stock": 80, "category": "Stationery"},
    "E301": {"name": "Wireless Mouse", "price": 699.00, "stock": 15, "category": "Electronics"},
    "E302": {"name": "USB-C Cable", "price": 349.00, "stock": 30, "category": "Electronics"},
    "E303": {"name": "Bluetooth Speaker", "price": 1999.00, "stock": 8, "category": "Electronics"},
    "A401": {"name": "Laptop Sleeve", "price": 899.00, "stock": 12, "category": "Accessories"},
}

promo_items = {"G102", "S202", "E302"}            # set of promotional product codes
cart = []                                         # list of [code, quantity]


def find_in_cart(code):
    for line in cart:
        if line[0] == code:
            return line
    return None


def add_to_cart():
    bu.print_inventory(inventory, promo_items)
    code = input("\nEnter product code: ").strip().upper()
    if code not in inventory:
        print("  Invalid product code.")
        return
    line = find_in_cart(code)
    already = line[1] if line else 0
    available = inventory[code]["stock"] - already
    if available <= 0:
        print("  Out of stock (all units already in your cart).")
        return
    try:
        qty = bu.validate_quantity(input(f"Quantity (available {available}): ").strip(), available)
    except ValueError as err:
        print(f"  Error: {err}")
        return
    if line:
        line[1] += qty
    else:
        cart.append([code, qty])
    print(f"  Added {qty} x {inventory[code]['name']} to cart.")


def remove_from_cart():
    if not cart:
        print("  Cart is empty.")
        return
    code = input("Enter product code to remove: ").strip().upper()
    line = find_in_cart(code)
    if line is None:
        print("  That item is not in the cart.")
        return
    cart.remove(line)
    print(f"  Removed {inventory[code]['name']} from cart.")


def show_cart():
    if not cart:
        print("  Cart is empty.")
        return
    print(f"\n{'Code':<6}{'Product':<24}{'Qty':>5}{'Price':>10}{'Amount':>12}")
    print("-" * 57)
    for code, qty in cart:
        item = inventory[code]
        print(f"{code:<6}{item['name']:<24}{qty:>5}{item['price']:>10.2f}{item['price'] * qty:>12.2f}")
    show_category_analysis()


def show_category_analysis():
    """Set operations on categories and promotional items."""
    cart_codes = {code for code, _ in cart}
    purchased_categories = {inventory[c]["category"] for c in cart_codes}
    all_categories = {item["category"] for item in inventory.values()}
    print("\n  Set analysis")
    print(f"   Unique categories purchased   : {sorted(purchased_categories)}")
    print(f"   Promo items in cart (A & B)   : {sorted(cart_codes & promo_items) or 'none'}")
    print(f"   Promo items missed  (B - A)   : {sorted(promo_items - cart_codes) or 'none'}")
    print(f"   Categories not yet explored   : {sorted(all_categories - purchased_categories) or 'none'}")


def checkout():
    if not cart:
        print("  Cart is empty - nothing to bill.")
        return
    subtotal = 0.0
    promo_saving = 0.0
    lines = []
    for code, qty in cart:
        item = inventory[code]
        amount = item["price"] * qty
        saving = round(amount * bu.PROMO_EXTRA_DISCOUNT / 100, 2) if code in promo_items else 0.0
        subtotal += amount
        promo_saving += saving
        lines.append((code, item, qty, amount, saving))

    after_promo = subtotal - promo_saving
    tier_percent = bu.get_discount_percent(after_promo)
    tier_discount = round(after_promo * tier_percent / 100, 2)

    total_gst = 0.0
    gst_details = []
    for code, item, qty, amount, saving in lines:
        taxable = (amount - saving) * (1 - tier_percent / 100)     # taxable value after discounts
        gst = bu.calculate_gst(taxable, item["category"])
        total_gst += gst
        gst_details.append((item["category"], bu.get_gst_rate(item["category"]), gst))

    grand_total = after_promo - tier_discount + total_gst
    payable, rounding = bu.round_off(grand_total)

    now = datetime.now()
    invoice_no = "INV" + now.strftime("%Y%m%d%H%M%S")
    print("\n" + "=" * 66)
    print(f"{'RUNGTA MART - TAX INVOICE':^66}")
    print("=" * 66)
    print(f"Invoice No : {invoice_no}")
    print(f"Date/Time  : {now.strftime('%d-%b-%Y  %I:%M:%S %p')}")
    print("-" * 66)
    print(f"{'Item':<24}{'Qty':>4}{'Rate':>10}{'Amount':>12}{'Promo':>8}{'GST%':>6}")
    print("-" * 66)
    for (code, item, qty, amount, saving), (_, rate, _) in zip(lines, gst_details):
        promo_txt = f"-{saving:.2f}" if saving else "-"
        print(f"{item['name']:<24}{qty:>4}{item['price']:>10.2f}{amount:>12.2f}{promo_txt:>8}{rate:>6}")
    print("-" * 66)
    print(f"{'Subtotal':<50}{bu.format_money(subtotal):>16}")
    print(f"{'Promotional savings (extra ' + str(bu.PROMO_EXTRA_DISCOUNT) + '%)':<50}{'- ' + bu.format_money(promo_saving):>16}")
    print(f"{'Tier discount (' + str(tier_percent) + '%)':<50}{'- ' + bu.format_money(tier_discount):>16}")
    print(f"{'GST (category-wise)':<50}{'+ ' + bu.format_money(total_gst):>16}")
    print(f"{'Round off':<50}{'+ ' + bu.format_money(rounding):>16}")
    print("=" * 66)
    print(f"{'AMOUNT PAYABLE':<50}{bu.format_money(payable):>16}")
    print("=" * 66)
    print(f"You saved {bu.format_money(promo_saving + tier_discount)} on this bill.  Thank you for shopping!")

    for code, qty in cart:                                          # update stock after billing
        inventory[code]["stock"] -= qty
    cart.clear()


MENU = """
------------------------------------------
   RETAIL INVENTORY & BILLING SYSTEM
------------------------------------------
  1. View inventory
  2. Add item to cart
  3. Remove item from cart
  4. View cart
  5. Checkout & print invoice
  6. Exit
------------------------------------------"""


def main():
    actions = {"1": lambda: bu.print_inventory(inventory, promo_items),
               "2": add_to_cart, "3": remove_from_cart, "4": show_cart, "5": checkout}
    while True:
        print(MENU)
        choice = input("Enter choice (1-6): ").strip()
        if choice == "6":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action is None:
            print("  Invalid choice.")
            continue
        action()


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nProgram terminated.")
