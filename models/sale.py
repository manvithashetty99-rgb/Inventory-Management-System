class Sale:
    def __init__(self, product_id, quantity, unit_price):
        self.product_id = product_id
        self.quantity = quantity
        self.unit_price = unit_price

    def calculate_total(self):
        return self.quantity * self.unit_price

    def __str__(self):
        return (
            f"Product ID: {self.product_id} | "
            f"Quantity: {self.quantity} | "
            f"Unit Price: ₹{self.unit_price} | "
            f"Total: ₹{self.calculate_total()}"
        )