from app.policies.base import DispatchPolicy


class SJFPolicy(DispatchPolicy):
    name = "SJF"

    def score_triplet(self, job, pharmacist, machine, now):
        return -job.process_time