import pandas as pd

from app.domain.metrics import compute_metrics


def summarize_results(results_by_policy, horizon):
    rows = []

    for policy_name, result in results_by_policy.items():
        jobs, pharmacists, machines = result
        metrics = compute_metrics(
            jobs=jobs,
            horizon=horizon,
            pharmacists=pharmacists,
            machines=machines,
        )
        metrics["policy"] = policy_name
        rows.append(metrics)

    df = pd.DataFrame(rows)
    return df[
        [
            "policy",
            "completed_jobs",
            "avg_flow_time",
            "avg_tardiness",
            "late_fraction",
            "max_tardiness",
            "p95_wait_time",
            "pharmacist_utilization",
            "machine_utilization",
        ]
    ]