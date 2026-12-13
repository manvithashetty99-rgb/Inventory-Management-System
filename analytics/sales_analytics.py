
import sqlite3


class SalesAnalytics:
    def __init__(self, db_name="inventory.db"):
        self.db_name = db_name

    def get_sales_summary(self):
        connection = sqlite3.connect(self.db_name)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    COUNT(*),
                    COALESCE(SUM(total_amount), 0),
                    COALESCE(SUM(quantity), 0),
                    COALESCE(AVG(total_amount), 0)
                FROM sales
            """)

            result = cursor.fetchone()

            return {
                "total_transactions": result[0],
                "total_revenue": result[1],
                "total_quantity_sold": result[2],
                "average_sale_amount": result[3]
            }

        finally:
            connection.close()

    def get_best_selling_products(self):
        connection = sqlite3.connect(self.db_name)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    p.product_id,
                    p.name,
                    SUM(s.quantity) AS quantity_sold,
                    SUM(s.total_amount) AS revenue
                FROM sales s
                JOIN products p
                    ON s.product_id = p.product_id
                GROUP BY p.product_id, p.name
                ORDER BY quantity_sold DESC, revenue DESC
            """)

            return cursor.fetchall()

        finally:
            connection.close()

    def get_recent_sales(self, limit=10):
        if limit <= 0:
            raise ValueError("Limit must be greater than zero.")

        connection = sqlite3.connect(self.db_name)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    sale_id,
                    product_id,
                    quantity,
                    unit_price,
                    total_amount,
                    sale_date
                FROM sales
                ORDER BY sale_id DESC
                LIMIT ?
            """, (limit,))

            return cursor.fetchall()

        finally:
            connection.close()
