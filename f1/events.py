
from dataclasses import dataclass

@dataclass
class LapEvent:
    lap: int
    description: str
    time_delta: float = 0.0
    kind: str = "info"
