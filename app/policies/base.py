from abc import ABC, abstractmethod


class DispatchPolicy(ABC):
    name = "BASE"

    @abstractmethod
    def score_triplet(self, job, pharmacist, machine, now):
        pass