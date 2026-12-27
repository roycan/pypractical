"""Product Stock Filter -- Family 140, Assessment 02 (starter).

Write the Product class yourself: its constructor and filter_by_stock(stock).
Do NOT modify DEFAULT_PRODUCTS.
"""

# The default stock list. Do NOT modify it.
# Schema: inum (text), name (text), price (number), stock (whole number)
DEFAULT_PRODUCTS = [
    {"inum": "A101", "name": "Notebook", "price": 45.0, "stock": 20},
    {"inum": "A102", "name": "Pen Set", "price": 25.5, "stock": 8},
    {"inum": "A103", "name": "Stapler", "price": 120.0, "stock": 5},
    {"inum": "A104", "name": "Folder", "price": 15.0, "stock": 50},
    {"inum": "A105", "name": "Calculator", "price": 350.0, "stock": 12},
]

# TODO: Write the Product class here, following the class specification in
#       problem.md.