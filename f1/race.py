
from dataclasses import dataclass, field
from typing import List, Optional
import random
from .models import Car, Driver, Track, MediumTire
from .events import LapEvent
from .config import PACE_MODIFIERS, SAFETY_CAR_PROB_PER_LAP, FUEL_BURN_KG_PER_LAP, FUEL_WEIGHT_PENALTY
from .utils import clamp

@dataclass
class LapRecord:
    lap: int
    time_s: float
    fuel_after: float
    tire_wear_after: float
    events: List[LapEvent] = field(default_factory=list)

@dataclass
class RaceResult:
    total_time_s: float
    laps_completed: int
    finished: bool
    failures: int
    log: List[LapRecord] = field(default_factory=list)

class RaceEngine:
    def __init__(self, track: Track, strategy, rng: Optional[random.Random]=None):
        self.track = track
        self.strategy = strategy
        self.rng = rng or random.Random()

    def simulate(self, total_laps: int, car: Car, driver: Driver) -> RaceResult:
        t_sum = 0.0; fails = 0; log: List[LapRecord] = []; finished = True
        for lap in range(1, total_laps+1):
            pace, pit, new_tire, fuel_add = self.strategy.decide(lap, total_laps, car, self.rng)
            ev: List[LapEvent] = []
            sc = self.rng.random() < SAFETY_CAR_PROB_PER_LAP
            pit_loss = 0.0
            if pit:
                if new_tire is None: new_tire = MediumTire()
                car.change_tire(new_tire); car.refuel(fuel_add)
                ev.append(LapEvent(lap, f"Pit: {new_tire.name}, +{fuel_add:.1f}kg", kind="pit"))
                pit_loss = self.track.pit_loss
            p = PACE_MODIFIERS[pace]; base = self.track.base_lap_time + p['lap_delta']
            if sc: base *= 1.10; ev.append(LapEvent(lap, "Safety car", kind="safety_car"))
            lap_time = base + car.fuel * FUEL_WEIGHT_PENALTY + pit_loss
            car.tire.wear = clamp(car.tire.wear + car.tire.lap_wear(p['wear_mult']), 0.0, 100.0)
            lap_time += car.tire.time_modifier()
            if self.rng.random() < car.tire.failure_prob(p['fail_mult']):
                fails += 1; finished = False
                ev.append(LapEvent(lap, f"{car.tire.name} failure", kind="failure"))
                t_sum += lap_time; log.append(LapRecord(lap, lap_time, car.fuel, car.tire.wear, ev)); break
            car.fuel = max(0.0, car.fuel - FUEL_BURN_KG_PER_LAP)
            t_sum += lap_time; log.append(LapRecord(lap, lap_time, car.fuel, car.tire.wear, ev))
        return RaceResult(t_sum, len(log), finished, fails, log)
