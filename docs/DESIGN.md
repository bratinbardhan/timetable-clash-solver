# Design Notes

## Conflict Modeling
Each section holds a tuple of `TimeSlot(day, start_min, end_min)`. Before running DFS, the solver builds a section-level conflict adjacency map so checking whether a candidate section clashes with already-chosen sections is a fast set lookup.

## Search Ordering (MRV)
Courses are ordered by fewest available sections first (breaking ties by highest total cross-course conflicts). This prunes dead branches near the top of the search tree.

## Scoring
Valid schedules are scored with configurable profiles (`balanced`, `compact`, `late`) weighing free weekdays, idle gaps longer than 30 minutes, early morning starts, and 4+ hour continuous marathons.

## C++17 Companion Engine
`cpp_engine/solver.cpp` mirrors the MRV + precomputed clash-matrix search over stdin/stdout for benchmarking larger synthetic catalogs.
