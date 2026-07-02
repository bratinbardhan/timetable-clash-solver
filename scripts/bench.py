import os
import sys
import tempfile
import time

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scripts.gen_catalog import make_catalog
from solver.backtrack import solve_timetables
from solver.cpp_bridge import run_cpp_solver
from solver.io_loader import load_json_catalog


def main():
    import json
    fd, path = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(make_catalog(num_courses=8, sections_per_course=4, seed=7), f)
        courses = load_json_catalog(path)

        t0 = time.perf_counter()
        py_res = solve_timetables(courses, max_results=500)
        py_ms = (time.perf_counter() - t0) * 1000
        print(f"Python solver: {len(py_res)} schedules in {py_ms:.2f} ms")

        for cand in ("cpp_engine/solver.exe", "cpp_engine/solver"):
            if os.path.isfile(cand):
                t1 = time.perf_counter()
                cpp_res = run_cpp_solver(courses, cand, max_results=500)
                cpp_ms = (time.perf_counter() - t1) * 1000
                print(f"C++ solver:    {len(cpp_res)} schedules in {cpp_ms:.2f} ms")
                break
        else:
            print("C++ solver binary not built yet (run 'make' inside cpp_engine/).")
    finally:
        os.remove(path)


if __name__ == "__main__":
    main()
