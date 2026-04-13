import numpy as np
from sklearn.neural_network import MLPRegressor

from app.policies.base import DispatchPolicy


class EMLPMatchingPolicy(DispatchPolicy):
    name = "EMLP_MATCHING"

    def __init__(self):
        self.models = []
        self.is_trained = False

    def _feature_vector(self, job, pharmacist, machine, now):
        slack = job.due_time - now - job.process_time
        age = max(0, now - job.release_time)

        return np.array([
            job.priority_weight,
            job.process_time,
            slack,
            age,
            len(job.required_skills),
            len(job.required_ingredients),
            len(pharmacist.skills),
            1.0 if machine.machine_type == job.required_machine_type else 0.0,
        ], dtype=float)

    def fit(self, jobs, pharmacists, machines):
        X = []
        y = []

        for job in jobs:
            for pharmacist in pharmacists:
                for machine in machines:
                    if not job.required_skills.issubset(pharmacist.skills):
                        continue
                    if machine.machine_type != job.required_machine_type:
                        continue

                    now = job.release_time
                    features = self._feature_vector(job, pharmacist, machine, now)

                    slack = max(1, job.due_time - now - job.process_time)
                    age = max(0, now - job.release_time)

                    target = (
                        6.0 * job.priority_weight
                        + 25.0 * (1.0 / slack)
                        + 2.0 * (1.0 / max(1, job.process_time))
                        + 0.05 * age
                    )

                    X.append(features)
                    y.append(target)

        X = np.array(X)
        y = np.array(y)

        seeds = [11, 22, 33]
        self.models = []

        for seed in seeds:
            model = MLPRegressor(
                hidden_layer_sizes=(32, 16),
                activation="relu",
                solver="adam",
                max_iter=600,
                random_state=seed,
            )
            model.fit(X, y)
            self.models.append(model)

        self.is_trained = True

    def score_triplet(self, job, pharmacist, machine, now):
        if not self.is_trained:
            raise RuntimeError("EMLP model has not been trained.")

        x = self._feature_vector(job, pharmacist, machine, now).reshape(1, -1)
        predictions = [model.predict(x)[0] for model in self.models]
        return float(np.mean(predictions))