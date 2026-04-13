import random
import numpy as np

from app.config import PHARMACIST_SKILLS, MACHINE_TYPES, INGREDIENT_NAMES
from app.domain.entities import Pharmacist, Machine, IngredientBatch, Job


def generate_pharmacists():
    pharmacists = [
        Pharmacist(id="P1", skills={"chemistry", "general"}),
        Pharmacist(id="P2", skills={"microbiology", "general"}),
        Pharmacist(id="P3", skills={"molecular", "general"}),
        Pharmacist(id="P4", skills={"chemistry", "microbiology", "general"}),
        Pharmacist(id="P5", skills={"chemistry", "molecular", "general"}),
    ]
    for p in pharmacists:
        p.busy_time = 0
    return pharmacists


def generate_machines():
    machines = [
        Machine(id="M1", machine_type="centrifuge"),
        Machine(id="M2", machine_type="pcr"),
        Machine(id="M3", machine_type="microscope"),
        Machine(id="M4", machine_type="hood"),
        Machine(id="M5", machine_type="centrifuge"),
    ]
    for m in machines:
        m.busy_time = 0
    return machines


def generate_inventory():
    inventory = []
    for idx, name in enumerate(INGREDIENT_NAMES, start=1):
        inventory.append(
            IngredientBatch(
                id=f"I{idx}",
                ingredient_name=name,
                quantity=1000.0,
                expiry_time=4000,
            )
        )
    return inventory


def generate_jobs(n=100, seed=42):
    random.seed(seed)
    np.random.seed(seed)

    jobs = []
    current_time = 0

    for i in range(n):
        current_time += np.random.poisson(lam=3)

        urgency = random.choices(
            ["routine", "urgent", "critical"],
            weights=[0.6, 0.3, 0.1],
            k=1,
        )[0]

        if urgency == "routine":
            due_gap = random.randint(80, 200)
            weight = 1.0
        elif urgency == "urgent":
            due_gap = random.randint(25, 70)
            weight = 3.0
        else:
            due_gap = random.randint(10, 35)
            weight = 8.0

        process_time = max(5, int(np.random.lognormal(mean=2.8, sigma=0.45)))
        skill = random.choice(PHARMACIST_SKILLS)
        machine_type = random.choice(MACHINE_TYPES)
        ingredient = random.choice(INGREDIENT_NAMES)
        quantity = round(random.uniform(1.0, 6.0), 2)

        jobs.append(
            Job(
                id=f"J{i+1:03d}",
                release_time=current_time,
                due_time=current_time + due_gap,
                priority_weight=weight,
                process_time=process_time,
                required_skills={skill},
                required_machine_type=machine_type,
                required_ingredients=[(ingredient, quantity)],
                family=random.choice(["blood", "urine", "dna"]),
            )
        )

    return jobs