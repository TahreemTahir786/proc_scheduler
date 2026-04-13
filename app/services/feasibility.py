from app.domain.entities import Job


def ingredient_feasible(job, inventory, now):
    totals = {}
    for batch in inventory:
        if batch.expiry_time > now and batch.quantity > 0:
            totals[batch.ingredient_name] = totals.get(batch.ingredient_name, 0.0) + batch.quantity

    for ingredient_name, qty_needed in job.required_ingredients:
        if totals.get(ingredient_name, 0.0) < qty_needed:
            return False
    return True


def get_available_pharmacists(job, pharmacists, now):
    return [
        p for p in pharmacists
        if p.available_from <= now and job.required_skills.issubset(p.skills)
    ]


def get_available_machines(job, machines, now):
    return [
        m for m in machines
        if m.available_from <= now and m.machine_type == job.required_machine_type
    ]


def build_feasible_triplets(job: Job, pharmacists, machines, inventory, now):
    if not ingredient_feasible(job, inventory, now):
        return []

    feasible_pharmacists = get_available_pharmacists(job, pharmacists, now)
    feasible_machines = get_available_machines(job, machines, now)

    triplets = []
    for p in feasible_pharmacists:
        for m in feasible_machines:
            triplets.append((job, p, m))

    return triplets