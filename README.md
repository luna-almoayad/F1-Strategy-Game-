# F1 Strategy Game

A small command-line simulator where you play as an F1 race engineer.  
Each lap you decide pace, pit stops, tire choice, and fuel load.  
The game models lap times, fuel burn, tire wear, pit stop delays, and random safety cars or failures.  

---

## Features
- **Interactive mode**: make strategy calls each lap.  
- **Auto mode**: let a simple AI handle decisions.  
- **Tires**: soft, medium, and hard compounds with different wear rates and failure risks.  
- **Fuel**: heavier cars are slower; ~1.6 kg is burned per lap.  
- **Safety cars**: occasional random slowdowns.  
- **API support**: load real circuit info from the [Ergast F1 API](http://ergast.com/mrd/) with `--ergast season round`.  
- **Logs**: results saved to CSV and JSON in a timestamped `runs/` folder.  

---

## Quick Start

Interactive with local Monza data:
```bash
python -m f1.ui_cli --track sample_data/track_monza.json --laps 22
```

Auto strategy:
```bash
python -m f1.ui_cli --track sample_data/track_monza.json --laps 22 --auto
```

Using Ergast (example: 2021 Italian GP, round 14):
```bash
python -m f1.ui_cli --ergast 2021 14 --laps 22 --auto
```

---

## Output

Example:
```
Finished: True  Laps: 22/22  Time: 1882.36s  Fails: 0
Logs -> runs/20250928_203211
```

- `lap_log.csv` → per-lap time, fuel, tire wear, events (pits, safety car, failures).  
- `summary.json` → final stats.  

---

## Project Structure
```
f1/
  config.py      # game constants
  models.py      # Car, Driver, Tire, Track classes
  race.py        # RaceEngine simulation loop
  strategy.py    # Human vs Auto strategy
  data_io.py     # file I/O + Ergast fetch
  ui_cli.py      # command-line interface
sample_data/
  track_monza.json
```
