
import argparse, random
from .data_io import load_track, fetch_track_data, default_car, default_driver, save_run, make_run_dir
from .race import RaceEngine
from .strategy import HumanStrategy, SimpleHeuristicStrategy

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--track', default='sample_data/track_monza.json')
    ap.add_argument('--ergast', nargs=2, type=int, help='season round')
    ap.add_argument('--laps', type=int, default=22)
    ap.add_argument('--seed', type=int, default=7)
    ap.add_argument('--auto', action='store_true')
    args=ap.parse_args()

    rng=random.Random(args.seed)
    if args.ergast:
        season, rnd = args.ergast
        try: track = fetch_track_data(season, rnd)
        except Exception as e: print('Ergast fetch failed, fallback to file'); track = load_track(args.track)
    else:
        track = load_track(args.track)

    car=default_car(); driver=default_driver()
    strat=SimpleHeuristicStrategy() if args.auto else HumanStrategy()
    engine=RaceEngine(track,strat,rng); result=engine.simulate(args.laps,car,driver)

    run_dir=make_run_dir()
    meta={'track':track.name,'laps':args.laps,'seed':args.seed,'strategy':type(strat).__name__}
    save_run(run_dir,result,meta)

    print(f"Finished: {result.finished}  Laps: {result.laps_completed}/{args.laps}  Time: {result.total_time_s:.2f}s  Fails: {result.failures}")
    print(f"Logs -> {run_dir}")

if __name__=='__main__': main()
