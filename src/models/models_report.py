import dataclasses


@dataclasses.dataclass
class Report:
    title: str
    position: str
    performance_summary: float 
