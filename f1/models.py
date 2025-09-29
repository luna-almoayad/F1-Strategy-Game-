
from dataclasses import dataclass
from .config import WEAR_PENALTY
from .utils import clamp

@dataclass
class Tire:
    name: str
    wear: float = 0.0
    wear_rate: float = 1.0
    failure_base_prob: float = 0.0005
    def lap_wear(self, pace_mult: float) -> float:
        return self.wear_rate * pace_mult
    def time_modifier(self) -> float:
        if self.wear < 30: return 0.0
        if self.wear < 60: return WEAR_PENALTY * 0.5
        if self.wear < 80: return WEAR_PENALTY * 1.0
        return WEAR_PENALTY * 1.6
    def failure_prob(self, fail_mult: float) -> float:
        w = (self.wear / 100.0) ** 2.1
        return self.failure_base_prob * (1.0 + 7.0 * w) * fail_mult

class SoftTire(Tire):
    def __init__(self): super().__init__("Soft", 0.0, 4.8, 0.0007)
class MediumTire(Tire):
    def __init__(self): super().__init__("Medium", 0.0, 3.4, 0.00055)
class HardTire(Tire):
    def __init__(self): super().__init__("Hard", 0.0, 2.4, 0.00045)

@dataclass
class Driver:
    name: str = "You"
    consistency: float = 0.45
    skill: float = -0.1

@dataclass
class Car:
    fuel_capacity: float
    fuel: float
    tire: Tire
    def refuel(self, kg: float):
        self.fuel = clamp(self.fuel + kg, 0.0, self.fuel_capacity)
    def change_tire(self, tire: Tire):
        self.tire = tire

@dataclass
class Track:
    name: str
    base_lap_time: float
    pit_loss: float
