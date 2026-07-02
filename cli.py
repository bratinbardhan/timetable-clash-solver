import argparse
from datetime import date
from solver.ics_export import export_ics
from solver.backtrack import solve_timetables
from solver.conflicts import course_conflict_summary, find_impossible_pairs
from solver.constraints import Constraints, parse_blocked_spec
from solver.io_loader import load_catalog
from solver.render import render_ascii, render_html, render_markdown
from solver.scoring import PROFILES, explain_score


def main():
    ap = argparse.ArgumentParser(description="Find clash-free course timetables.")
    ap.add_argument("catalog", help="Path to course catalog (.json or .csv)")
    ap.add_argument("--top", type=int, default=3, help="Number of top schedules to print")
    ap.add_argument("--profile", choices=list(PROFILES.keys()), default="balanced")
    ap.add_argument("--block", action="append", default=[], help="Block personal window, e.g. 'Fri 14:00-17:00'")
    ap.add_argument("--keep-lunch", action="store_true", help="Keep 13:00-14:00 free")
    ap.add_argument("--max-hours", type=float, default=None, help="Max class hours per day")
    ap.add_argument("--conflicts", action="store_true", help="Print conflict graph summary")
    ap.add_argument("--export-html", default=None)
    ap.add_argument("--export-md", default=None)
    ap.add_argument("--export-ics", default=None)
    args = ap.parse_args()

    courses = load_catalog(args.catalog)
    if args.conflicts:
        print("Course Conflict Summary (code | sections | cross-clashes):")
        for code, n_sec, clashes in course_conflict_summary(courses):
            print(f"  {code:<8s}  {n_sec} sec  {clashes} clashes")
        bad = find_impossible_pairs(courses)
        if bad:
            print("Always-clashing pairs:", ", ".join(f"{a}<->{b}" for a, b in bad))
        print()
    cfg = Constraints(
        blocked=tuple(parse_blocked_spec(b) for b in args.block),
        max_daily_minutes=int(args.max_hours * 60) if args.max_hours else None,
        keep_lunch_free=args.keep_lunch,
    )
    ranked = solve_timetables(courses, constraints=cfg, profile=args.profile)
    if not ranked:
        print("No clash-free timetable found under current constraints.")
        bad = find_impossible_pairs(courses)
        if bad:
            print("Hard clashing course pairs:", ", ".join(f"{a} vs {b}" for a, b in bad))
        else:
            print("Hint: try relaxing --block, --keep-lunch, or --max-hours.")
        return

    print(f"Found {len(ranked)} valid schedule(s). Showing top {min(args.top, len(ranked))}:\n")
    for idx, (score, sched) in enumerate(ranked[:args.top], start=1):
        info = explain_score(sched, PROFILES[args.profile])
        print(f"=== Option #{idx} | Score {score} | Days: {info['active_days']} | Gaps: {info['idle_gap_hours']}h ===")
        print(render_ascii(sched))
        print()


    best = ranked[0][1]
    if args.export_html:
        with open(args.export_html, "w", encoding="utf-8") as f:
            f.write(render_html(best))
        print(f"Wrote HTML timetable to {args.export_html}")
    if args.export_md:
        with open(args.export_md, "w", encoding="utf-8") as f:
            f.write(render_markdown(best))
        print(f"Wrote Markdown timetable to {args.export_md}")
    if args.export_ics:
        with open(args.export_ics, "w", encoding="utf-8") as f:
            f.write(export_ics(best, date(2026, 8, 3)))
        print(f"Wrote ICS calendar to {args.export_ics}")


if __name__ == "__main__":
    main()
