import numpy as np


def compute_metrics(jobs, horizon, pharmacists=None, machines=None):
    completed = [j for j in jobs if j.end_time is not None]

    if not completed:
        return {
            "completed_jobs": 0,
            "avg_flow_time": None,
            "avg_tardiness": None,
            "late_fraction": None,
            "max_tardiness": None,
            "p95_wait_time": None,
            "pharmacist_utilization": None,
            "machine_utilization": None,
        }

    flow_times = [j.end_time - j.release_time for j in completed]
    tardiness = [max(0, j.end_time - j.due_time) for j in completed]
    wait_times = [j.start_time - j.release_time for j in completed if j.start_time is not None]

    pharmacist_utilization = None
    machine_utilization = None

    if pharmacists:
        total_busy = sum(getattr(p, "busy_time", 0) for p in pharmacists)
        total_capacity = len(pharmacists) * horizon
        pharmacist_utilization = total_busy / total_capacity if total_capacity > 0 else None

    if machines:
        total_busy = sum(getattr(m, "busy_time", 0) for m in machines)
        total_capacity = len(machines) * horizon
        machine_utilization = total_busy / total_capacity if total_capacity > 0 else None

    return {
        "completed_jobs": len(completed),
        "avg_flow_time": float(np.mean(flow_times)),
        "avg_tardiness": float(np.mean(tardiness)),
        "late_fraction": float(np.mean([t > 0 for t in tardiness])),
        "max_tardiness": int(np.max(tardiness)),
        "p95_wait_time": float(np.percentile(wait_times, 95)) if wait_times else None,
        "pharmacist_utilization": pharmacist_utilization,
        "machine_utilization": machine_utilization,
    }