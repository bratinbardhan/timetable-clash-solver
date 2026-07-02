import argparse
from solver.backtrack import solve_timetables
from solver.constraints import Constraints, parse_blocked_spec
from solver.io_loader import load_catalog
from solver.render import render_ascii
from solver.scoring import PROFILES, explain_score


def main():
    ap = argparse.ArgumentParser(description="Find clash-free course timetables.")
    ap.add_argument("catalog", help="Path to course catalog (.json or .csv)")
    ap.add_argument("--top", type=int, default=3, help="Number of top schedules to print")
    ap.add_argument("--profile", choices=list(PROFILES.keys()), default="balanced")
    ap.add_argument("--block", action="append", default=[], help="Block personal window, e.g. 'Fri 14:00-17:00'")
    ap.add_argument("--keep-lunch", action="store_true", help="Keep 13:00-14:00 free")
    ap.add_argument("--max-hours", type=float, default=None, help="Max class hours per day")
    args = ap.parse_args()

    courses = load_catalog(args.catalog)
    cfg = Constraints(
        blocked=tuple(parse_blocked_spec(b) for b in args.block),
        max_daily_minutes=int(args.max_hours * 60) if args.max_hours else None,
        keep_lunch_free=args.keep_lunch,
    )
    ranked = solve_timetables(courses, constraints=cfg, profile=args.profile)
    if not ranked:
        print("No clash-free timetable found.")
        return

    print(f"Found {len(ranked)} valid schedule(s). Showing top {min(args.top, len(ranked))}:\n")
    for idx, (score, sched) in enumerate(ranked[:args.top], start=1):
        info = explain_score(sched, PROFILES[args.profile])
        print(f"=== Option #{idx} | Score {score} | Days: {info['active_days']} | Gaps: {info['idle_gap_hours']}h ===")
        print(render_ascii(sched))
        print()


if __name__ == "__main__":
    main()
