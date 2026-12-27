"""Family 180, Assessment 01 (solution).

Cookie Ordering App: one order and the cookies it holds, implemented from
the UML class diagram published in problem.md.
"""


class Cookie:
    """One cookie on the menu: a flavor and its price."""

    def __init__(self, flavor, price):
        """Store the flavor and the price exactly as given."""
        self.flavor = flavor
        self.price = price

    def describe(self):
        """Return the published label: flavor, ' costs ', then the price."""
        return self.flavor + " costs " + str(self.price)


class Order:
    """One buyer's order: who placed it and the cookies it holds."""

    def __init__(self, buyer):
        """Store the buyer and start this order with its own empty list."""
        self.buyer = buyer
        self.cookies = []

    def add_cookie(self, cookie):
        """Append the given cookie object to this order."""
        self.cookies.append(cookie)

    def total(self):
        """Return the sum of the prices of every cookie in this order."""
        total = 0.0
        for cookie in self.cookies:
            total = total + cookie.price
        return total


if __name__ == "__main__":
    first = Cookie("Choco Chip", 12.5)
    second = Cookie("Oatmeal Raisin", 10.0)
    order = Order("Ada")

    order.add_cookie(first)
    order.add_cookie(second)

    print(first.describe())
    print(order.total())
