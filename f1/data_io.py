
import os, json, csv, datetime, requests
from .models import Track, Car, Driver, MediumTire
from .config import DEFAULT_FUEL_CAPACITY

def load_track(path: str) -> Track:
    with open(path, 'r') as f: d = json.load(f)
    return Track(name=d.get('name','Unknown'), base_lap_time=d.get('base_lap_time',80.0), pit_loss=d.get('pit_loss',22.0))

def fetch_track_data(season: int, round_num: int) -> Track:
    url = f"http://ergast.com/api/f1/{season}/{round_num}.json"
    r = requests.get(url, timeout=10); r.raise_for_status(); data = r.json()
    race = data['MRData']['RaceTable']['Races'][0]
    name = race['Circuit']['circuitName']
    return Track(name=name, base_lap_time=80.0, pit_loss=22.0)

def default_car() -> Car:
    return Car(fuel_capacity=DEFAULT_FUEL_CAPACITY, fuel=78.0, tire=MediumTire())

def default_driver() -> Driver:
    return Driver(name='You', consistency=0.45, skill=-0.1)

def save_run(run_dir: str, result, meta: dict):
    os.makedirs(run_dir, exist_ok=True)
    with open(os.path.join(run_dir, 'lap_log.csv'),'w',newline='') as f:
        w=csv.writer(f); w.writerow(['lap','time_s','fuel_after_kg','tire_wear_%','events'])
        for r in result.log:
            ev=' | '.join(e.description for e in r.events)
            w.writerow([r.lap,f"{r.time_s:.3f}",f"{r.fuel_after:.2f}",f"{r.tire_wear_after:.1f}",ev])
    with open(os.path.join(run_dir,'summary.json'),'w') as f:
        json.dump({'meta':meta,'result':{'total_time_s':round(result.total_time_s,3),'laps_completed':result.laps_completed,'finished':result.finished,'failures':result.failures}},f,indent=2)

def make_run_dir(root: str='runs')->str:
    ts=datetime.datetime.now().strftime('%Y%m%d_%H%M%S'); p=os.path.join(root,ts); os.makedirs(p,exist_ok=True); return p
