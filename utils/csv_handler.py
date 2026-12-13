import csv


def read_products_from_csv(filename):
    products = []

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            products.append(row)

    return products