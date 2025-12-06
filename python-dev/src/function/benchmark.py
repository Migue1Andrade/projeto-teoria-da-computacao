import time
import statistics

def run_benchmark(sort_function, input_data, iterations=20):
    execution_times_ms = []

    for execution_index in range(iterations):
        data_copy = input_data.copy()

        start_time_ns = time.perf_counter_ns()
        sort_function(data_copy)
        end_time_ns = time.perf_counter_ns()

        duration_ms = (end_time_ns - start_time_ns) / 1_000_000
        execution_times_ms.append(duration_ms)

    average_time = statistics.mean(execution_times_ms)
    std_dev = statistics.stdev(execution_times_ms) if len(execution_times_ms) > 1 else 0.0

    return {
        "average_ms": average_time,
        "standard_deviation": std_dev,
        "all_samples": execution_times_ms
    }
