"""
Safely import the sample CSV dataset into the existing inventory.db.

Safety behavior:
- Does not delete or overwrite existing rows.
- Matches existing suppliers by email (or name if email is blank).
- Matches existing products by name + category.
- Does not change stock/prices for products that already exist.
- Adds each sample sale only once, using an import tracking table.
- Uses a single SQLite transaction; a failed import is rolled back.
"""
import csv
import sqlite3
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
DATA_DIR = PROJECT_DIR / "data"
DB_PATH = PROJECT_DIR / "inventory.db"
BATCH_NAME = "sample_inventory_500_v1"


def read_csv(filename):
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Dataset file not found: {path}")
    with path.open("r", newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def import_dataset():
    suppliers = read_csv("suppliers.csv")
    products = read_csv("products.csv")
    sales = read_csv("sales.csv")

    connection = sqlite3.connect(DB_PATH, timeout=30)
    try:
        connection.execute("PRAGMA foreign_keys = ON")
        cursor = connection.cursor()

        # Confirm expected application tables exist before making changes.
        existing_tables = {
            row[0] for row in cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
        }
        required = {"suppliers", "products", "sales"}
        missing = required - existing_tables
        if missing:
            raise RuntimeError(
                "Missing database tables: " + ", ".join(sorted(missing)) +
                ". Run your application/database initialization first."
            )

        # This metadata table tracks which dataset rows were imported.
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS dataset_import_log (
                batch_name TEXT NOT NULL,
                row_type TEXT NOT NULL,
                source_key TEXT NOT NULL,
                imported_id INTEGER,
                PRIMARY KEY (batch_name, row_type, source_key)
            )
        """)

        # Map source supplier keys to database IDs; never overwrite existing supplier data.
        supplier_ids = {}
        for supplier in suppliers:
            row = cursor.execute(
                """SELECT supplier_id FROM suppliers
                   WHERE LOWER(email) = LOWER(?) AND email <> '' LIMIT 1""",
                (supplier["email"],)
            ).fetchone()
            if row is None:
                row = cursor.execute(
                    """SELECT supplier_id FROM suppliers
                       WHERE LOWER(name) = LOWER(?) LIMIT 1""",
                    (supplier["name"],)
                ).fetchone()
            if row is None:
                cursor.execute(
                    """INSERT INTO suppliers (name, phone, email, address)
                       VALUES (?, ?, ?, ?)""",
                    (supplier["name"], supplier["phone"],
                     supplier["email"], supplier["address"])
                )
                supplier_id = cursor.lastrowid
            else:
                supplier_id = row[0]
            supplier_ids[supplier["supplier_key"]] = supplier_id

        # Map sample product keys to database IDs; existing stock/prices remain untouched.
        product_ids = {}
        for product in products:
            row = cursor.execute(
                """SELECT product_id FROM products
                   WHERE LOWER(name) = LOWER(?) AND LOWER(category) = LOWER(?)
                   LIMIT 1""",
                (product["name"], product["category"])
            ).fetchone()
            if row is None:
                cursor.execute(
                    """INSERT INTO products
                       (name, category, price, quantity, reorder_level, supplier_id)
                       VALUES (?, ?, ?, ?, ?, ?)""",
                    (
                        product["name"], product["category"],
                        float(product["price"]), int(product["quantity"]),
                        int(product["reorder_level"]),
                        supplier_ids[product["supplier_key"]]
                    )
                )
                product_id = cursor.lastrowid
            else:
                product_id = row[0]
            product_ids[product["product_key"]] = product_id

        added_sales = 0
        skipped_sales = 0
        for sale in sales:
            already_imported = cursor.execute(
                """SELECT 1 FROM dataset_import_log
                   WHERE batch_name=? AND row_type='sale' AND source_key=?""",
                (BATCH_NAME, sale["sale_key"])
            ).fetchone()
            if already_imported:
                skipped_sales += 1
                continue

            product_id = product_ids.get(sale["product_key"])
            if product_id is None:
                raise ValueError(
                    f"Unknown product key in sales dataset: {sale['product_key']}"
                )

            # Keep sales history separate from current stock. Importing historical
            # sales must not reduce today's inventory quantities.
            cursor.execute(
                """INSERT INTO sales
                   (product_id, quantity, unit_price, total_amount, sale_date)
                   VALUES (?, ?, ?, ?, ?)""",
                (
                    product_id, int(sale["quantity"]),
                    float(sale["unit_price"]), float(sale["total_amount"]),
                    sale["sale_date"]
                )
            )
            sale_id = cursor.lastrowid
            cursor.execute(
                """INSERT INTO dataset_import_log
                   (batch_name, row_type, source_key, imported_id)
                   VALUES (?, 'sale', ?, ?)""",
                (BATCH_NAME, sale["sale_key"], sale_id)
            )
            added_sales += 1

        connection.commit()
        print("Dataset import completed successfully.")
        print(f"Suppliers in dataset: {len(suppliers)}")
        print(f"Products in dataset: {len(products)}")
        print(f"Sales rows in dataset: {len(sales)}")
        print(f"New sales imported this run: {added_sales}")
        print(f"Sales already imported and skipped: {skipped_sales}")
        print("Existing supplier/product records were not overwritten.")
        print("Historical sales import did not change current stock.")
        print(f"Database: {DB_PATH}")

    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


if __name__ == "__main__":
    import_dataset()
