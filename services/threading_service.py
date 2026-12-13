import threading


def calculate_stock_value(product):
    value = product.get_price() * product.get_quantity()

    print(
        f"{product.name}: ₹{value}"
    )


def process_products(products):
    threads = []

    for product in products:
        thread = threading.Thread(
            target=calculate_stock_value,
            args=(product,)
        )

        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    print("All threads completed.")