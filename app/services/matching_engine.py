from app.services.feasibility import build_feasible_triplets


def build_all_triplets(jobs, pharmacists, machines, inventory, now):
    triplets = []
    for job in jobs:
        triplets.extend(
            build_feasible_triplets(job, pharmacists, machines, inventory, now)
        )
    return triplets


def greedy_select_non_conflicting_triplets(scored_triplets):
    """
    scored_triplets: list of (score, job, pharmacist, machine)
    Returns a set of non-conflicting assignments for this time step.
    Each job can appear once, each pharmacist once, each machine once.
    """
    selected = []
    used_jobs = set()
    used_pharmacists = set()
    used_machines = set()

    for score, job, pharmacist, machine in sorted(scored_triplets, key=lambda x: x[0], reverse=True):
        if job.id in used_jobs:
            continue
        if pharmacist.id in used_pharmacists:
            continue
        if machine.id in used_machines:
            continue

        selected.append((score, job, pharmacist, machine))
        used_jobs.add(job.id)
        used_pharmacists.add(pharmacist.id)
        used_machines.add(machine.id)

    return selected