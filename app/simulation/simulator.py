from copy import deepcopy

from app.services.feasibility import build_feasible_triplets
from app.services.matching_engine import greedy_select_non_conflicting_triplets


class Simulator:
    def __init__(self, jobs, pharmacists, machines, inventory, policy):
        self.jobs = deepcopy(jobs)
        self.pharmacists = deepcopy(pharmacists)
        self.machines = deepcopy(machines)
        self.inventory = deepcopy(inventory)
        self.policy = policy
        self.now = 0

        for p in self.pharmacists:
            if not hasattr(p, "busy_time"):
                p.busy_time = 0

        for m in self.machines:
            if not hasattr(m, "busy_time"):
                m.busy_time = 0

    def _get_ready_jobs(self):
        return [
            j for j in self.jobs
            if not j.is_started() and j.release_time <= self.now
        ]

    def _consume_inventory(self, job):
        for ingredient_name, qty_needed in job.required_ingredients:
            remaining = qty_needed

            candidate_batches = sorted(
                [
                    b for b in self.inventory
                    if b.ingredient_name == ingredient_name and b.expiry_time > self.now and b.quantity > 0
                ],
                key=lambda b: b.expiry_time
            )

            for batch in candidate_batches:
                if remaining <= 0:
                    break

                used = min(batch.quantity, remaining)
                batch.quantity -= used
                remaining -= used

    def _build_scored_triplets(self, ready_jobs):
        scored_triplets = []

        for job in ready_jobs:
            feasible_triplets = build_feasible_triplets(
                job,
                self.pharmacists,
                self.machines,
                self.inventory,
                self.now
            )

            for job_obj, pharmacist, machine in feasible_triplets:
                score = self.policy.score_triplet(job_obj, pharmacist, machine, self.now)
                scored_triplets.append((score, job_obj, pharmacist, machine))

        return scored_triplets

    def _start_assignments(self, assignments):
        for score, job, pharmacist, machine in assignments:
            job.start_time = self.now
            job.end_time = self.now + job.process_time
            job.assigned_pharmacist_id = pharmacist.id
            job.assigned_machine_id = machine.id

            pharmacist.available_from = job.end_time
            machine.available_from = job.end_time

            pharmacist.busy_time += job.process_time
            machine.busy_time += job.process_time

            self._consume_inventory(job)

    def step(self):
        ready_jobs = self._get_ready_jobs()

        if not ready_jobs:
            self.now += 1
            return

        scored_triplets = self._build_scored_triplets(ready_jobs)

        if not scored_triplets:
            self.now += 1
            return

        selected_assignments = greedy_select_non_conflicting_triplets(scored_triplets)

        if not selected_assignments:
            self.now += 1
            return

        self._start_assignments(selected_assignments)
        self.now += 1

    def run(self, horizon=5000):
        while self.now < horizon:
            if all(j.is_started() for j in self.jobs):
                break
            self.step()

        return self.jobs, self.pharmacists, self.machines