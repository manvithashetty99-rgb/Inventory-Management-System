import pandas as pd


def create_inventory_dataframe(products):
    data = []

    for product in products:
        data.append({
            "Name": product.name,
            "Category": product.category,
            "Price": product.get_price(),
            "Quantity": product.get_quantity(),
            "Stock Value": product.get_price() * product.get_quantity()
        })

    return pd.DataFrame(data)


def get_category_summary(dataframe):
    return dataframe.groupby("Category")["Stock Value"].sum()