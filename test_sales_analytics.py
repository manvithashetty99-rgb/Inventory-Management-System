
from analytics.sales_analytics import SalesAnalytics


analytics = SalesAnalytics()

print("SALES SUMMARY")
print("--------------------")

summary = analytics.get_sales_summary()

for key, value in summary.items():
    print(f"{key}: {value}")

print("\nBEST-SELLING PRODUCTS")
print("--------------------")

products = analytics.get_best_selling_products()

if products:
    for product in products:
        print(
            f"ID: {product[0]} | "
            f"Name: {product[1]} | "
            f"Quantity Sold: {product[2]} | "
            f"Revenue: ₹{product[3]:.2f}"
        )
else:
    print("No sales recorded yet.")
