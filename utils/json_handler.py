import json


def read_products_from_json(filename):
    with open(filename, "r", encoding="utf-8") as file:
        products = json.load(file)

    return products