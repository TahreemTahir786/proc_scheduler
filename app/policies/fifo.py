from app.policies.base import DispatchPolicy


class FIFOPolicy(DispatchPolicy):
    name = "FIFO"

    def score_triplet(self, job, pharmacist, machine, now):
        return -job.release_time