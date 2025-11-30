import dataclasses


@dataclasses.dataclass
class Employee:
    name: str
    position: str
    completed_tasks: int
    performance: float
    skills: list
    team: str
    experience_years: int
