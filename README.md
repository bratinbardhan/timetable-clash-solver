# timetable-clash-solver

Zero-dependency Python + C++17 course and lab timetable conflict solver.

Features:
- Loads course catalogs from JSON or CSV (handles UTF-8 BOM and duplicate rows)
- Precomputed conflict graph + MRV backtracking search
- Personal constraints: `--block "Fri 14:00-17:00"`, `--keep-lunch`, `--max-hours 4`
- Preference profiles (`balanced`, `compact`, `late`) with score breakdown
- Exports to ASCII, Markdown table, printable HTML, and recurring `.ics` calendar
- Optional C++17 engine (`cpp_engine/solver.cpp`) and Python vs C++ benchmark script

Usage:
    python cli.py data/cse_sem3.json --conflicts --keep-lunch --profile compact
    python cli.py data/electives_large.json --block "Fri 14:00-17:00" --export-html out.html --export-ics sem.ics

Run tests:
    python run_tests.py

Build and benchmark C++17 engine (optional):
    g++ -O2 -std=c++17 -Wall -Wextra cpp_engine/solver.cpp -o cpp_engine/solver
    python scripts/bench.py
