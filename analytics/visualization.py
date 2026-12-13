import sqlite3
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime


class SalesVisualization:
    def __init__(self, db_name="inventory.db"):
        self.db_name = db_name

    # --------------------------------------------------
    # 1. Get Best-Selling Products Data
    # --------------------------------------------------
    def get_best_selling_data(self):
        connection = sqlite3.connect(self.db_name)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    p.name,
                    SUM(s.quantity) AS total_sold
                FROM sales s
                JOIN products p
                    ON s.product_id = p.product_id
                GROUP BY p.product_id, p.name
                ORDER BY total_sold DESC
                LIMIT 10
            """)

            return cursor.fetchall()

        finally:
            connection.close()

    # --------------------------------------------------
    # 2. Get Sales Revenue Distribution Data
    # --------------------------------------------------
    def get_sales_distribution(self):
        connection = sqlite3.connect(self.db_name)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    p.name,
                    SUM(s.total_amount) AS total_revenue
                FROM sales s
                JOIN products p
                    ON s.product_id = p.product_id
                GROUP BY p.product_id, p.name
                ORDER BY total_revenue DESC
                LIMIT 8
            """)

            return cursor.fetchall()

        finally:
            connection.close()

    # --------------------------------------------------
    # 3. Get Daily Revenue Trend Data
    # --------------------------------------------------
    def get_revenue_by_date(self):
        connection = sqlite3.connect(self.db_name)

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT
                    DATE(sale_date) AS sale_day,
                    SUM(total_amount) AS daily_revenue
                FROM sales
                WHERE sale_date IS NOT NULL
                GROUP BY DATE(sale_date)
                ORDER BY DATE(sale_date)
            """)

            return cursor.fetchall()

        finally:
            connection.close()

    # --------------------------------------------------
    # 4. Best-Selling Products Bar Chart
    # --------------------------------------------------
    def show_best_selling_chart(self):
        rows = self.get_best_selling_data()

        if not rows:
            print("No sales data available for the best-selling chart.")
            return

        names = [row[0] for row in rows]
        quantities = [int(row[1]) for row in rows]

        fig, ax = plt.subplots(figsize=(11, 7))

        # Reverse the lists so the highest value appears at the top.
        names = names[::-1]
        quantities = quantities[::-1]

        bars = ax.barh(names, quantities)

        ax.set_title("Top 10 Best-Selling Products", fontsize=15)
        ax.set_xlabel("Quantity Sold")
        ax.set_ylabel("Product Name")
        ax.bar_label(bars, padding=3)
        ax.grid(axis="x", alpha=0.3)
        ax.set_axisbelow(True)

        fig.tight_layout()
        plt.show()

    # --------------------------------------------------
    # 5. Sales Revenue Distribution Pie Chart
    # --------------------------------------------------
    def show_sales_distribution_chart(self):
        rows = self.get_sales_distribution()

        if not rows:
            print("No sales data available for the distribution chart.")
            return

        names = [row[0] for row in rows]
        revenue = [float(row[1]) for row in rows]

        fig, ax = plt.subplots(figsize=(11, 7))

        wedges, _, _ = ax.pie(
            revenue,
            labels=None,
            autopct="%1.1f%%",
            startangle=90,
            pctdistance=0.7
        )

        legend_labels = [
            f"{name} (₹{amount:,.2f})"
            for name, amount in zip(names, revenue)
        ]

        ax.legend(
            wedges,
            legend_labels,
            title="Top 8 Products by Revenue",
            loc="center left",
            bbox_to_anchor=(1, 0.5),
            fontsize=9
        )

        ax.set_title(
            "Sales Revenue Distribution by Product",
            fontsize=14
        )
        ax.axis("equal")

        fig.tight_layout()
        plt.show()

    # --------------------------------------------------
    # 6. Daily Sales Revenue Line Chart
    # --------------------------------------------------
    def show_revenue_trend_chart(self):
        rows = self.get_revenue_by_date()

        if not rows:
            print("No sales data available for the revenue chart.")
            return

        dates = []
        revenue = []

        for sale_day, daily_revenue in rows:
            try:
                parsed_date = datetime.strptime(
                    str(sale_day)[:10], "%Y-%m-%d"
                )
                dates.append(parsed_date)
                revenue.append(float(daily_revenue or 0))
            except (ValueError, TypeError):
                # Skip dates that cannot be interpreted.
                continue

        if not dates:
            print("No valid sale dates are available for the chart.")
            return

        fig, ax = plt.subplots(figsize=(12, 6))

        ax.plot(
            dates,
            revenue,
            marker="o",
            markersize=3,
            linewidth=1.5
        )

        ax.set_title("Daily Sales Revenue", fontsize=15)
        ax.set_xlabel("Date")
        ax.set_ylabel("Revenue (₹)")

        # Display a manageable number of date labels.
        ax.xaxis.set_major_locator(
            mdates.AutoDateLocator(maxticks=10)
        )
        ax.xaxis.set_major_formatter(
            mdates.DateFormatter("%d %b %Y")
        )

        fig.autofmt_xdate(rotation=35)
        ax.grid(True, alpha=0.3)
        ax.set_axisbelow(True)

        fig.tight_layout()
        plt.show()


# Optional standalone test
if __name__ == "__main__":
    charts = SalesVisualization()

    charts.show_best_selling_chart()
    charts.show_sales_distribution_chart()
    charts.show_revenue_trend_chart()