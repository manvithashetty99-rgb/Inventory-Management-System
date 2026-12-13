import time


def measure_performance(function, *args, **kwargs):
    start_time = time.perf_counter()

    result = function(*args, **kwargs)

    end_time = time.perf_counter()

    execution_time = end_time - start_time

    print(
        f"{function.__name__} execution time: "
        f"{execution_time:.6f} seconds"
    )

    return result
def optimized_inventory_value():
    return sum(range(1, 100000))