import asyncio


async def process_product(product_name):
    print(f"Starting: {product_name}")

    await asyncio.sleep(1)

    print(f"Completed: {product_name}")


async def process_products(product_names):
    tasks = []

    for product_name in product_names:
        task = asyncio.create_task(
            process_product(product_name)
        )
        tasks.append(task)

    await asyncio.gather(*tasks)


def run_async_processing(product_names):
    asyncio.run(process_products(product_names))