from app.config import N_JOBS, SIMULATION_HORIZON, RANDOM_SEED
from app.simulation.generator import (
    generate_jobs,
    generate_pharmacists,
    generate_machines,
    generate_inventory,
)
from app.simulation.simulator import Simulator

from app.policies.fifo import FIFOPolicy
from app.policies.edf import EDFPolicy
from app.policies.sjf import SJFPolicy
from app.policies.matching import MatchingPolicy
from app.policies.emlp_matching import EMLPMatchingPolicy

from app.reporting.compare import summarize_results
from app.reporting.plots import plot_metric_bar


def build_policies(jobs, pharmacists, machines):
    emlp = EMLPMatchingPolicy()
    emlp.fit(jobs, pharmacists, machines)

    return {
        "FIFO": FIFOPolicy(),
        "EDF": EDFPolicy(),
        "SJF": SJFPolicy(),
        "MATCHING": MatchingPolicy(),
        "EMLP_MATCHING": emlp,
    }


def main():
    jobs = generate_jobs(n=N_JOBS, seed=RANDOM_SEED)
    pharmacists = generate_pharmacists()
    machines = generate_machines()
    inventory = generate_inventory()

    policies = build_policies(jobs, pharmacists, machines)

    results_by_policy = {}

    for policy_name, policy in policies.items():
        simulator = Simulator(
            jobs=jobs,
            pharmacists=pharmacists,
            machines=machines,
            inventory=inventory,
            policy=policy,
        )
        results_by_policy[policy_name] = simulator.run(horizon=SIMULATION_HORIZON)

    df = summarize_results(results_by_policy, SIMULATION_HORIZON)
    print(df.to_string(index=False))

    plot_metric_bar(df, "avg_flow_time")
    plot_metric_bar(df, "avg_tardiness")
    plot_metric_bar(df, "late_fraction")


if __name__ == "__main__":
    main()