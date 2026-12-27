"""Cafe Sales by Category -- Family 160, Assessment 01 (teacher solution)."""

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


class Cafe:
    """Represents the cafe's weekly sales log as a collection of records."""

    def __init__(self):
        """Initialize the sales log with a copy of the default records.

        Every Cafe object owns its own list and its own dictionaries, so one
        object can never change another object's sales log.
        """
        self.sales = [dict(record) for record in DEFAULT_SALES]

    def aggregate_sales(self):
        """Group sales by category and compute three aggregates per category.

        Records are grouped by their category, keeping first-appearance key
        order. Each category maps to items_sold (sum of quantity_sold),
        total_revenue (sum of unit_price * quantity_sold, rounded to two
        decimals) and avg_unit_price (unweighted mean of unit_price, rounded
        to two decimals). Nothing is printed and no record is changed.

        Returns:
            dict: category -> aggregate dictionary; empty dict when there are
            no records.
        """
        grouped = {}
        for record in self.sales:
            grouped.setdefault(record["category"], []).append(record)

        result = {}
        for category, records in grouped.items():
            result[category] = {
                "items_sold": sum(record["quantity_sold"] for record in records),
                "total_revenue": round(
                    sum(record["unit_price"] * record["quantity_sold"]
                        for record in records), 2),
                "avg_unit_price": round(
                    sum(record["unit_price"] for record in records) / len(records), 2),
            }
        return result


if __name__ == "__main__":
    print(Cafe().aggregate_sales())
