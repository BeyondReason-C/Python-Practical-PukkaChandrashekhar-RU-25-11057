# Name      : Pukka Chandrashekhar
# Roll No.  : RU-25-11057 (ERP ID)
# Unit      : Unit 2 - Python Collections, Modules & Functions
# Question  : 2.1 - Modular Retail Inventory & Billing System (custom helper module)
"""Helper module used by Q2_1_retail_billing_system.py."""

import math

# GST slab (%) per product category; anything else uses DEFAULT_GST
GST_RATES = {"Grocery": 5, "Stationery": 12, "Electronics": 18, "Accessories": 18}
DEFAULT_GST = 18

# Tiered discount: (minimum subtotal, discount %) - checked from highest to lowest
DISCOUNT_TIERS = [(5000, 15), (2000, 10), (1000, 5), (0, 0)]

PROMO_EXTRA_DISCOUNT = 5          # extra % off on promotional items


def format_money(amount):
    return f"Rs. {amount:,.2f}"


def get_discount_percent(subtotal):
    """Return tiered discount % for the given subtotal."""
    for minimum, percent in DISCOUNT_TIERS:
        if subtotal >= minimum:
            return percent
    return 0


def get_gst_rate(category):
    return GST_RATES.get(category, DEFAULT_GST)


def calculate_gst(amount, category):
    """GST amount on a taxable value (rounded to 2 decimals)."""
    return round(amount * get_gst_rate(category) / 100, 2)


def validate_quantity(raw, available):
    """Convert text to a positive int not exceeding `available`; raise ValueError otherwise."""
    try:
        qty = int(raw)
    except ValueError:
        raise ValueError("Quantity must be a whole number.")
    if qty <= 0:
        raise ValueError("Quantity must be greater than zero.")
    if qty > available:
        raise ValueError(f"Only {available} unit(s) available.")
    return qty


def round_off(total):
    """Round the payable amount UP to the next whole rupee using math.ceil."""
    payable = math.ceil(total)
    return payable, round(payable - total, 2)


def print_inventory(inventory, promo_items):
    print(f"\n{'Code':<6}{'Product':<24}{'Category':<13}{'Price':>10}{'Stock':>7}  Promo")
    print("-" * 68)
    for code, item in inventory.items():
        tag = "  *" if code in promo_items else ""
        print(f"{code:<6}{item['name']:<24}{item['category']:<13}{item['price']:>10.2f}{item['stock']:>7}{tag}")
    print("(* = promotional item, extra %d%% off)" % PROMO_EXTRA_DISCOUNT)
