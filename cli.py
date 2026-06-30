import argparse
from solver.backtrack import solve_timetables
from solver.io_loader import load_catalog
from solver.render import render_ascii
from solver.scoring import PROFILES, explain_score


def main():
    ap = argparse.ArgumentParser(description="Find clash-free course timetables.")
    ap.add_argument("catalog", help="Path to course catalog (.json or .csv)")
    ap.add_argument("--top", type=int, default=3, help="Number of top schedules to print")
    args = ap.parse_args()

    courses = load_catalog(args.catalog)
    ranked = solve_timetables(courses)
    if not ranked:
        print("No clash-free timetable found.")
        return

    print(f"Found {len(ranked)} valid schedule(s). Showing top {min(args.top, len(ranked))}:\n")
    for idx, (score, sched) in enumerate(ranked[:args.top], start=1):
        info = explain_score(sched, PROFILES["balanced"])
        print(f"=== Option #{idx} | Score {score} | Days: {info['active_days']} | Gaps: {info['idle_gap_hours']}h ===")
        print(render_ascii(sched))
        print()


if __name__ == "__main__":
    main()
