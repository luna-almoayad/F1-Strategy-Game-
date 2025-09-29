
from dataclasses import dataclass
import random
from .models import Car, SoftTire, MediumTire, HardTire

class Strategy:
    def decide(self, lap: int, total_laps: int, car: Car, rng: random.Random):
        raise NotImplementedError

@dataclass
class HumanStrategy(Strategy):
    def decide(self, lap: int, total_laps: int, car: Car, rng: random.Random):
        print(f"Lap {lap}/{total_laps}  fuel={car.fuel:.1f}kg  {car.tire.name} wear={car.tire.wear:.1f}%")
        pace = input("pace [c/n/a]: ").strip().lower()
        pace = {'c':'conservative','n':'normal','a':'aggressive'}.get(pace,'normal')
        pit = input("pit? [y/N]: ").strip().lower() == 'y'
        new_tire = None; fuel_add = 0.0
        if pit:
            t = input("tire [s/m/h]: ").strip().lower()
            new_tire = SoftTire() if t=='s' else (MediumTire() if t=='m' else HardTire())
            try: fuel_add = float(input("fuel to add (kg): ").strip())
            except: fuel_add = 0.0
        return pace, pit, new_tire, max(0.0, fuel_add)

@dataclass
class SimpleHeuristicStrategy(Strategy):
    def decide(self, lap: int, total_laps: int, car: Car, rng: random.Random):
        remaining = total_laps - lap + 1
        if car.tire.wear > 75 or car.fuel > 75: pace = 'conservative'
        elif car.tire.wear < 35 and car.fuel < 45: pace = 'aggressive'
        else: pace = 'normal'
        pit = False; new_tire = None; fuel_add = 0.0
        if car.tire.wear > 82 or car.fuel < 12:
            pit = True
            new_tire = SoftTire() if remaining <= 10 else (MediumTire() if remaining <= 20 else HardTire())
            fuel_add = 30.0
        return pace, pit, new_tire, fuel_add
