"""Cafe Sales by Category -- Family 160, Assessment 01 (starter).

Write the Cafe class yourself: its constructor __init__(self) and
aggregate_sales(). Do NOT modify DEFAULT_SALES.
"""

# The cafe's weekly sales log. Do NOT modify it.
# The 20 original SG 19 Activity 2 records, in their original order.
# Schema: id (whole number), day (text), item (text), category (text),
#         unit_price (number), quantity_sold (whole number)
DEFAULT_SALES = [
    {"id": 201, "day": "Monday", "item": "Iced Caramel Macchiato", "category": "Coffee", "unit_price": 3.5, "quantity_sold": 40},
    {"id": 202, "day": "Monday", "item": "Taro Milk Tea", "category": "Milk Tea", "unit_price": 4.00, "quantity_sold": 35},
    {"id": 203, "day": "Tuesday", "item": "Fresh Orange Juice", "category": "Juice", "unit_price": 3.00, "quantity_sold": 25},
    {"id": 204, "day": "Tuesday", "item": "Mineral Water 500ml", "category": "Water", "unit_price": 1.00, "quantity_sold": 80},
    {"id": 205, "day": "Wednesday", "item": "Americano", "category": "Coffee", "unit_price": 2.8, "quantity_sold": 50},
    {"id": 206, "day": "Wednesday", "item": "Boba Milk Tea", "category": "Milk Tea", "unit_price": 4.5, "quantity_sold": 60},
    {"id": 207, "day": "Thursday", "item": "Mango Smoothie Juice", "category": "Juice", "unit_price": 3.8, "quantity_sold": 30},
    {"id": 208, "day": "Thursday", "item": "Sparkling Water", "category": "Water", "unit_price": 1.5, "quantity_sold": 45},
    {"id": 209, "day": "Friday", "item": "Spanish Latte", "category": "Coffee", "unit_price": 4.00, "quantity_sold": 65},
    {"id": 210, "day": "Friday", "item": "Matcha Milk Tea", "category": "Milk Tea", "unit_price": 4.2, "quantity_sold": 55},
    {"id": 211, "day": "Friday", "item": "Apple Juice", "category": "Juice", "unit_price": 2.5, "quantity_sold": 30},
    {"id": 212, "day": "Saturday", "item": "Cold Brew Coffee", "category": "Coffee", "unit_price": 3.8, "quantity_sold": 45},
    {"id": 213, "day": "Saturday", "item": "Brown Sugar Milk Tea", "category": "Milk Tea", "unit_price": 4.8, "quantity_sold": 70},
    {"id": 214, "day": "Saturday", "item": "Watermelon Juice", "category": "Juice", "unit_price": 3.2, "quantity_sold": 40},
    {"id": 215, "day": "Saturday", "item": "Mineral Water 500ml", "category": "Water", "unit_price": 1.00, "quantity_sold": 90},
    {"id": 216, "day": "Sunday", "item": "Mocha Frappe", "category": "Coffee", "unit_price": 4.2, "quantity_sold": 35},
    {"id": 217, "day": "Sunday", "item": "Wintermelon Milk Tea", "category": "Milk Tea", "unit_price": 3.9, "quantity_sold": 50},
    {"id": 218, "day": "Sunday", "item": "Lemonade Juice", "category": "Juice", "unit_price": 2.8, "quantity_sold": 35},
    {"id": 219, "day": "Sunday", "item": "Mineral Water 500ml", "category": "Water", "unit_price": 1.00, "quantity_sold": 75},
    {"id": 220, "day": "Wednesday", "item": "Mineral Water 500ml", "category": "Water", "unit_price": 1.00, "quantity_sold": 60},
]

# TODO: Write the Cafe class here, following the class specification in
#       problem.md.
