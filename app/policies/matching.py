from app.policies.base import DispatchPolicy


class MatchingPolicy(DispatchPolicy):
    name = "MATCHING"

    def score_triplet(self, job, pharmacist, machine, now):
        slack = max(1, job.due_time - now - job.process_time)
        age = max(0, now - job.release_time)

        skill_bonus = len(pharmacist.skills.intersection(job.required_skills))
        machine_bonus = 1.0 if machine.machine_type == job.required_machine_type else 0.0

        score = (
            6.0 * job.priority_weight
            + 25.0 * (1.0 / slack)
            + 2.0 * (1.0 / max(1, job.process_time))
            + 0.05 * age
            + 1.5 * skill_bonus
            + 1.0 * machine_bonus
        )
        return score