
import sqlite3


class ProductService:
    def __init__(self, db_name="inventory.db"):
        self.db_name = db_name

    def add_product(self, product):
        connection = sqlite3.connect(self.db_name)
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO products
            (name, category, price, quantity, reorder_level)
            VALUES (?, ?, ?, ?, ?)
        """, (
            product.name,
            product.category,
            product.get_price(),
            product.get_quantity(),
            product.reorder_level
        ))

        connection.commit()

        product_id = cursor.lastrowid

        connection.close()

        return product_id

    def get_all_products(self):
        connection = sqlite3.connect(self.db_name)
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                product_id,
                name,
                category,
                price,
                quantity,
                reorder_level
            FROM products
        """)

        products = cursor.fetchall()

        connection.close()

        return products

    def update_product(
        self,
        product_id,
        price,
        quantity,
        reorder_level
    ):
        connection = sqlite3.connect(self.db_name)
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE products
            SET price = ?,
                quantity = ?,
                reorder_level = ?
            WHERE product_id = ?
        """, (
            price,
            quantity,
            reorder_level,
            product_id
        ))

        connection.commit()

        rows_updated = cursor.rowcount

        connection.close()

        return rows_updated

    def delete_product(self, product_id):
        connection = sqlite3.connect(self.db_name)
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM products
            WHERE product_id = ?
        """, (product_id,))

        connection.commit()

        rows_deleted = cursor.rowcount

        connection.close()

        return rows_deleted


    def restock_product(self, product_id, quantity):
        if quantity <= 0:
            raise ValueError("Restock quantity must be greater than zero.")

        connection = sqlite3.connect(self.db_name)

        try:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT quantity FROM products WHERE product_id = ?",
                (product_id,)
            )

            product = cursor.fetchone()

            if product is None:
                raise ValueError("Product ID not found.")

            cursor.execute("""
                UPDATE products
                SET quantity = quantity + ?
                WHERE product_id = ?
            """, (quantity, product_id))

            connection.commit()
            return cursor.rowcount

        except Exception:
            connection.rollback()
            raise

        finally:
            connection.close()