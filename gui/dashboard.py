import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox
from pathlib import Path
from datetime import datetime

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


DB_PATH = Path(__file__).resolve().parents[1] / "inventory.db"


class DashboardFrame(ttk.Frame):
    def __init__(self, parent, db_path=DB_PATH):
        super().__init__(parent, padding=15)

        self.db_path = str(db_path)
        self.metric_labels = {}

        self.configure(style="Dashboard.TFrame")

        self.create_styles()
        self.create_header()
        self.create_metric_cards()
        self.create_low_stock_table()
        self.create_charts()

        self.refresh_dashboard()

    def create_styles(self):
        style = ttk.Style()

        style.configure(
            "Dashboard.TFrame",
            background="#F3F6FB"
        )

        style.configure(
            "DashboardTitle.TLabel",
            font=("Segoe UI", 22, "bold"),
            foreground="#183153"
        )

        style.configure(
            "DashboardSubtitle.TLabel",
            font=("Segoe UI", 10),
            foreground="#65758B"
        )

        style.configure(
            "MetricTitle.TLabel",
            font=("Segoe UI", 10),
            foreground="#65758B"
        )

        style.configure(
            "MetricValue.TLabel",
            font=("Segoe UI", 20, "bold"),
            foreground="#183153"
        )

        style.configure(
            "SectionTitle.TLabel",
            font=("Segoe UI", 13, "bold"),
            foreground="#183153"
        )

        style.configure(
            "Dashboard.Treeview",
             rowheight=32,
             font=("Segoe UI", 10),
             background="#FFFFFF",
             foreground="#183153",
             fieldbackground="#FFFFFF"
        )

        style.configure(
            "Dashboard.Treeview.Heading",
             font=("Segoe UI", 10, "bold"),
             background="#DCE8F5",
             foreground="#183153",
             padding=(8, 10)
        )

        style.map(
            "Dashboard.Treeview",
             background=[("selected", "#C7DDF5")],
             foreground=[("selected", "#183153")]
        )

    def create_header(self):
        header = ttk.Frame(self)
        header.pack(fill="x", pady=(0, 18))

        title_area = ttk.Frame(header)
        title_area.pack(side="left", fill="x", expand=True)

        ttk.Label(
            title_area,
            text="Inventory Dashboard",
            style="DashboardTitle.TLabel"
        ).pack(anchor="w")

        ttk.Label(
            title_area,
            text="Inventory overview, sales performance and stock alerts",
            style="DashboardSubtitle.TLabel"
        ).pack(anchor="w", pady=(4, 0))

        ttk.Button(
            header,
            text="Refresh Dashboard",
            command=self.refresh_dashboard
        ).pack(side="right", padx=5)

    def create_metric_cards(self):
        cards_frame = ttk.Frame(self)
        cards_frame.pack(fill="x", pady=(0, 18))

        cards = [
            ("products", "TOTAL PRODUCTS", "0"),
            ("stock", "UNITS IN STOCK", "0"),
            ("value", "INVENTORY VALUE", "₹0.00"),
            ("revenue", "TOTAL REVENUE", "₹0.00"),
            ("transactions", "SALES TRANSACTIONS", "0"),
            ("low_stock", "LOW-STOCK PRODUCTS", "0"),
        ]

        for column in range(3):
            cards_frame.columnconfigure(column, weight=1)

        for index, (key, title, initial_value) in enumerate(cards):
            row = index // 3
            column = index % 3

            card = tk.Frame(
                cards_frame,
                bg="white",
                highlightbackground="#DCE4EF",
                highlightthickness=1,
                padx=14,
                pady=12
            )
            card.grid(
                row=row,
                column=column,
                sticky="nsew",
                padx=5,
                pady=5
            )

            tk.Label(
                card,
                text=title,
                bg="white",
                fg="#65758B",
                font=("Segoe UI", 9, "bold")
            ).pack(anchor="w")

            value_label = tk.Label(
                card,
                text=initial_value,
                bg="white",
                fg="#183153",
                font=("Segoe UI", 19, "bold")
            )
            value_label.pack(anchor="w", pady=(8, 0))

            self.metric_labels[key] = value_label

    def create_charts(self):
        charts_frame = ttk.Frame(self)
        charts_frame.pack(fill="both", expand=True, pady=(0, 18))

        charts_frame.columnconfigure(0, weight=3)
        charts_frame.columnconfigure(1, weight=2)
        charts_frame.rowconfigure(0, weight=1)

        self.figure = Figure(
            figsize=(10, 4),
            dpi=100,
            facecolor="white"
        )

        self.revenue_ax = self.figure.add_subplot(121)
        self.products_ax = self.figure.add_subplot(122)

        self.figure.subplots_adjust(
            left=0.09,
            right=0.97,
            top=0.88,
            bottom=0.22,
            wspace=0.35
        )

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            master=charts_frame
        )

        self.canvas.get_tk_widget().grid(
            row=0,
            column=0,
            columnspan=2,
            sticky="nsew"
        )

    def create_low_stock_table(self):
        section = ttk.Frame(self)
        section.pack(fill="x", pady=(0, 5))

        ttk.Label(
            section,
            text="Low-Stock Alerts",
            style="SectionTitle.TLabel"
        ).pack(anchor="w", pady=(0, 8))

        columns = (
            "product_id",
            "name",
            "quantity",
            "reorder_level"
        )

        self.stock_table = ttk.Treeview(
            section,
            columns=columns,
            show="headings",
            height=5,
            style="Dashboard.Treeview"
        )

        self.stock_table.heading(
            "product_id",
            text="Product ID"
        )
        self.stock_table.heading(
            "name",
            text="Product Name"
        )
        self.stock_table.heading(
            "quantity",
            text="Current Stock"
        )
        self.stock_table.heading(
            "reorder_level",
            text="Reorder Level"
        )

        self.stock_table.column("product_id", width=90)
        self.stock_table.column("name", width=260)
        self.stock_table.column("quantity", width=120)
        self.stock_table.column("reorder_level", width=120)

        scrollbar = ttk.Scrollbar(
            section,
            orient="vertical",
            command=self.stock_table.yview
        )
        self.stock_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.stock_table.pack(
            side="left",
            fill="x",
            expand=True
        )
        scrollbar.pack(side="right", fill="y")

    def get_dashboard_data(self):
        connection = sqlite3.connect(self.db_path)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    COUNT(*),
                    COALESCE(SUM(quantity), 0),
                    COALESCE(SUM(price * quantity), 0),
                    COALESCE(SUM(
                        CASE
                            WHEN quantity <= reorder_level THEN 1
                            ELSE 0
                        END
                    ), 0)
                FROM products
            """)
            inventory = cursor.fetchone()

            cursor.execute("""
                SELECT
                    COUNT(*),
                    COALESCE(SUM(total_amount), 0)
                FROM sales
            """)
            sales = cursor.fetchone()

            cursor.execute("""
                SELECT
                    DATE(sale_date),
                    SUM(total_amount)
                FROM sales
                WHERE sale_date IS NOT NULL
                GROUP BY DATE(sale_date)
                ORDER BY DATE(sale_date)
            """)
            revenue_by_date = cursor.fetchall()

            cursor.execute("""
                SELECT
                    p.name,
                    SUM(s.quantity) AS quantity_sold
                FROM sales s
                JOIN products p
                    ON p.product_id = s.product_id
                GROUP BY p.product_id, p.name
                ORDER BY quantity_sold DESC
                LIMIT 5
            """)
            best_sellers = cursor.fetchall()

            cursor.execute("""
                SELECT
                    product_id,
                    name,
                    quantity,
                    reorder_level
                FROM products
                WHERE quantity <= reorder_level
                ORDER BY quantity ASC, name ASC
                LIMIT 20
            """)
            low_stock = cursor.fetchall()

            return {
                "inventory": inventory,
                "sales": sales,
                "revenue_by_date": revenue_by_date,
                "best_sellers": best_sellers,
                "low_stock": low_stock,
            }

        finally:
            connection.close()

    def refresh_dashboard(self):
        try:
            data = self.get_dashboard_data()

            total_products, total_stock, inventory_value, low_stock_count = (
                data["inventory"]
            )
            transactions, total_revenue = data["sales"]

            self.metric_labels["products"].config(
                text=f"{total_products:,}"
            )
            self.metric_labels["stock"].config(
                text=f"{total_stock:,}"
            )
            self.metric_labels["value"].config(
                text=f"₹{inventory_value:,.2f}"
            )
            self.metric_labels["revenue"].config(
                text=f"₹{total_revenue:,.2f}"
            )
            self.metric_labels["transactions"].config(
                text=f"{transactions:,}"
            )
            self.metric_labels["low_stock"].config(
                text=f"{low_stock_count:,}"
            )

            self.update_charts(
                data["revenue_by_date"],
                data["best_sellers"]
            )

            self.update_low_stock_table(data["low_stock"])

        except sqlite3.Error as error:
            messagebox.showerror(
                "Dashboard Database Error",
                f"Could not load dashboard data:\n{error}",
                parent=self.winfo_toplevel()
            )

        except Exception as error:
            messagebox.showerror(
                "Dashboard Error",
                f"Could not refresh dashboard:\n{error}",
                parent=self.winfo_toplevel()
            )

    def update_charts(self, revenue_rows, best_sellers):
        self.revenue_ax.clear()
        self.products_ax.clear()

        dates = []
        amounts = []

        for sale_date, amount in revenue_rows:
            try:
                parsed_date = datetime.strptime(
                    str(sale_date)[:10],
                    "%Y-%m-%d"
                )
                dates.append(parsed_date)
                amounts.append(float(amount or 0))
            except (ValueError, TypeError):
                continue

        if dates:
            self.revenue_ax.plot(
                dates,
                amounts,
                marker="o",
                markersize=3,
                linewidth=1.5
            )
            self.revenue_ax.tick_params(
                axis="x",
                labelrotation=35,
                labelsize=8
            )
            self.revenue_ax.xaxis.set_major_locator(
                __import__(
                    "matplotlib.dates",
                    fromlist=["AutoDateLocator"]
                ).AutoDateLocator(maxticks=6)
            )
            self.revenue_ax.xaxis.set_major_formatter(
                __import__(
                    "matplotlib.dates",
                    fromlist=["DateFormatter"]
                ).DateFormatter("%d %b")
            )
            self.revenue_ax.set_title("Daily Revenue")
            self.revenue_ax.set_ylabel("Revenue (₹)")
            self.revenue_ax.grid(axis="y", alpha=0.25)
        else:
            self.revenue_ax.text(
                0.5, 0.5,
                "No sales data available",
                ha="center", va="center",
                transform=self.revenue_ax.transAxes
            )
            self.revenue_ax.set_title("Daily Revenue")

        if best_sellers:
            names = [row[0] for row in best_sellers][::-1]
            quantities = [
                int(row[1] or 0) for row in best_sellers
            ][::-1]

            bars = self.products_ax.barh(names, quantities)
            self.products_ax.bar_label(bars, padding=3)
            self.products_ax.set_title("Top 5 Products Sold")
            self.products_ax.set_xlabel("Units Sold")
            self.products_ax.tick_params(axis="y", labelsize=8)
            self.products_ax.grid(axis="x", alpha=0.25)
        else:
            self.products_ax.text(
                0.5, 0.5,
                "No sales data available",
                ha="center", va="center",
                transform=self.products_ax.transAxes
            )
            self.products_ax.set_title("Top 5 Products Sold")

        self.figure.tight_layout()
        self.canvas.draw_idle()

    def update_low_stock_table(self, rows):
        for item in self.stock_table.get_children():
            self.stock_table.delete(item)

        for row in rows:
            self.stock_table.insert("", "end", values=row)
