from app.policies.base import DispatchPolicy


class EDFPolicy(DispatchPolicy):
    name = "EDF"

    def score_triplet(self, job, pharmacist, machine, now):
        return -job.due_time