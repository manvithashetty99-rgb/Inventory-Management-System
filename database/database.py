from pathlib import Path
import sqlite3
import logging


class Database:
    def __init__(self, db_name="inventory.db"):
        project_root = Path(__file__).resolve().parent.parent
        self.db_name = project_root / db_name

    def connect(self):
        """Create and return a connection to the SQLite database."""
        return sqlite3.connect(self.db_name)

    def create_tables(self):
        """Create all required database tables."""

        connection = self.connect()
        cursor = connection.cursor()

        # Supplier table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS suppliers (
                supplier_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT NOT NULL,
                email TEXT NOT NULL,
                address TEXT
            )
        """)

        # Product table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                product_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                price REAL NOT NULL CHECK(price >= 0),
                quantity INTEGER NOT NULL CHECK(quantity >= 0),
                reorder_level INTEGER NOT NULL CHECK(reorder_level >= 0),
                supplier_id INTEGER,
                FOREIGN KEY (supplier_id)
                    REFERENCES suppliers(supplier_id)
            )
        """)

        # Sales table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS sales (
                sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL CHECK(quantity > 0),
                unit_price REAL NOT NULL CHECK(unit_price >= 0),
                total_amount REAL NOT NULL CHECK(total_amount >= 0),
                sale_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (product_id)
                    REFERENCES products(product_id)
            )
        """)

        connection.commit()
        connection.close()

        logging.info("Database tables created successfully.")