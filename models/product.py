class Product:
    def __init__(self, name, category, price, quantity, reorder_level):
        self.name = name
        self.category = category

        # Encapsulated attributes
        self.__price = price
        self.__quantity = quantity

        self.reorder_level = reorder_level

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    @staticmethod
    def validate_product_data(price, quantity, reorder_level):
        if price < 0:
            raise ValueError("Price cannot be negative.")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")

        if reorder_level < 0:
            raise ValueError("Reorder level cannot be negative.")

        return True

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["name"],
            data["category"],
            data["price"],
            data["quantity"],
            data["reorder_level"]
        )

    def __str__(self):
        return f"{self.name} | {self.category} | ₹{self.__price} | Stock: {self.__quantity}"
    def __add__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
    def needs_reorder(self):
        return self.__quantity <= self.reorder_level

        return self.__quantity + other.__quantity
class ElectronicProduct(Product):
    def calculate_discount(self):
        return self.get_price() * 0.10


class GroceryProduct(Product):
    def calculate_discount(self):
        return self.get_price() * 0.05