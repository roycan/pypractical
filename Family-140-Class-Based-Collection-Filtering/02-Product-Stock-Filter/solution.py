"""Product Stock Filter -- Family 140, Assessment 02 (teacher solution)."""

# The default stock list. Do NOT modify it.
# Schema: inum (text), name (text), price (number), stock (whole number)
DEFAULT_PRODUCTS = [
    {"inum": "A101", "name": "Notebook", "price": 45.0, "stock": 20},
    {"inum": "A102", "name": "Pen Set", "price": 25.5, "stock": 8},
    {"inum": "A103", "name": "Stapler", "price": 120.0, "stock": 5},
    {"inum": "A104", "name": "Folder", "price": 15.0, "stock": 50},
    {"inum": "A105", "name": "Calculator", "price": 350.0, "stock": 12},
]


class Product:
    """Represents a shop's stock list."""

    def __init__(self):
        """Initialize the stock list with a copy of the default products.

        Every Product object owns its own list and its own dictionaries, so
        one object can never change another object's stock list.
        """
        self.products = [dict(record) for record in DEFAULT_PRODUCTS]

    def filter_by_stock(self, stock):
        """Print every product whose stock is at or below stock.

        Products are printed in collection order, one per line, as
        "<inum> (<name>) - Stock: <stock>". Nothing is printed when no
        product is at or below the threshold.

        Args:
            stock (int): The highest stock quantity to print.

        Returns:
            None: This method only prints.
        """
        for product in self.products:
            if product["stock"] <= stock:
                print(f"{product['inum']} ({product['name']}) - "
                      f"Stock: {product['stock']}")


if __name__ == "__main__":
    report = Product()
    report.filter_by_stock(15)
    report.filter_by_stock(4)