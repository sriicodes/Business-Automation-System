
import time

metrics = {
    "total_orders": 0,
    "successful_orders": 0,
    "failed_orders": 0,
    "total_processing_time": 0.0
}


def record_success(start_time):
    elapsed = time.perf_counter() - start_time

    metrics["total_orders"] += 1
    metrics["successful_orders"] += 1
    metrics["total_processing_time"] += elapsed


def record_failure():
    metrics["total_orders"] += 1
    metrics["failed_orders"] += 1


def get_metrics():
    total = metrics["total_orders"]
    successful = metrics["successful_orders"]

    average_time = (
        metrics["total_processing_time"] / successful
        if successful > 0 else 0
    )

    return {
        **metrics,
        "average_processing_time": round(average_time, 6)
    }
