
import sqlite3


class SalesService:
    def __init__(self, db_name="inventory.db"):
        self.db_name = db_name

    def add_sale(self, product_id, quantity, unit_price):
        if quantity <= 0:
            raise ValueError(
                "Sale quantity must be greater than zero."
            )

        if unit_price < 0:
            raise ValueError(
                "Unit price cannot be negative."
            )

        connection = sqlite3.connect(self.db_name)

        try:
            cursor = connection.cursor()

            # Check whether the product exists and has enough stock.
            cursor.execute(
                "SELECT quantity FROM products WHERE product_id = ?",
                (product_id,)
            )

            product = cursor.fetchone()

            if product is None:
                raise ValueError("Product ID not found.")

            available_stock = product[0]

            if quantity > available_stock:
                raise ValueError(
                    f"Insufficient stock! Available quantity: "
                    f"{available_stock}"
                )

            total_amount = quantity * unit_price

            # Save the sale.
            cursor.execute("""
                INSERT INTO sales
                (product_id, quantity, unit_price, total_amount)
                VALUES (?, ?, ?, ?)
            """, (
                product_id,
                quantity,
                unit_price,
                total_amount
            ))

            sale_id = cursor.lastrowid

            # Reduce inventory stock.
            cursor.execute("""
                UPDATE products
                SET quantity = quantity - ?
                WHERE product_id = ?
            """, (quantity, product_id))

            connection.commit()
            return sale_id

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()

    def get_all_sales(self):
        connection = sqlite3.connect(self.db_name)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT sale_id, product_id, quantity,
                       unit_price, total_amount
                FROM sales
                ORDER BY sale_id DESC
            """)

            return cursor.fetchall()

        finally:
            connection.close()
