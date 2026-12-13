from multiprocessing import Process


def calculate_square(number):
    result = number * number
    print(f"Square of {number}: {result}")


def process_numbers(numbers):
    processes = []

    for number in numbers:
        process = Process(
            target=calculate_square,
            args=(number,)
        )

        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    print("All processes completed.")