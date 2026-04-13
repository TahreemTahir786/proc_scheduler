from dataclasses import dataclass
from typing import List, Optional, Set


@dataclass
class Pharmacist:
    id: str
    skills: Set[str]
    available_from: int = 0


@dataclass
class Machine:
    id: str
    machine_type: str
    available_from: int = 0


@dataclass
class IngredientBatch:
    id: str
    ingredient_name: str
    quantity: float
    expiry_time: int


@dataclass
class Job:
    id: str
    release_time: int
    due_time: int
    priority_weight: float
    process_time: int
    required_skills: Set[str]
    required_machine_type: str
    required_ingredients: List[tuple[str, float]]
    family: str

    start_time: Optional[int] = None
    end_time: Optional[int] = None
    assigned_pharmacist_id: Optional[str] = None
    assigned_machine_id: Optional[str] = None

    def is_started(self) -> bool:
        return self.start_time is not None

    def is_completed(self) -> bool:
        return self.end_time is not None