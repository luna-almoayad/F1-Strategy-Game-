# F1 Strategy Game (CLI)

Pick pace, pits, tire, and fuel. Sim simulates lap times with tire wear, failures, safety cars, and fuel mass.  
Now supports loading track info from the **Ergast F1 API** by season/round.

## Run
```bash
# interactive, local sample Monza
python -m f1.ui_cli --track sample_data/track_monza.json --laps 22 --seed 7

# auto, using Ergast (2021 Italian GP, round 14)
python -m f1.ui_cli --ergast 2021 14 --laps 22 --auto
```
Logs saved in `runs/<timestamp>/` as CSV + JSON.
