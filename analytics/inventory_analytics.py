
import sqlite3


class InventoryAnalytics:
    def __init__(self, db_name="inventory.db"):
        self.db_name = db_name

    def get_inventory_summary(self):
        connection = sqlite3.connect(self.db_name)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    COUNT(*),
                    COALESCE(SUM(quantity), 0),
                    COALESCE(SUM(price * quantity), 0)
                FROM products
            """)

            total_products, total_stock, inventory_value = cursor.fetchone()

            cursor.execute("""
                SELECT COUNT(*)
                FROM products
                WHERE quantity <= reorder_level
            """)

            low_stock_count = cursor.fetchone()[0]

            return {
                "total_products": total_products,
                "total_stock": total_stock,
                "inventory_value": inventory_value,
                "low_stock_count": low_stock_count
            }

        finally:
            connection.close()

    def get_low_stock_products(self):
        connection = sqlite3.connect(self.db_name)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT product_id, name, quantity, reorder_level
                FROM products
                WHERE quantity <= reorder_level
                ORDER BY quantity ASC
            """)

            return cursor.fetchall()

        finally:
            connection.close()