import cProfile


def profile_function(function, *args, **kwargs):
    profiler = cProfile.Profile()

    profiler.enable()

    result = function(*args, **kwargs)

    profiler.disable()

    profiler.print_stats(sort="cumtime")

    return result