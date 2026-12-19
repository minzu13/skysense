# SkySense

Heat-aware route planning for Constanța, Romania. **Work in progress**, not an
operational warning or emergency-guidance system.

## What exists today
- `dijkstra.py`, `astar.py`: shortest-path search without / with a heuristic,
  with automated tests.
- `benchmark.py`: comparison of both algorithms on synthetic grid graphs.
- `street_cost.py`, `demo_routes.py`, `sweep.py`: a street cost that combines
  travel time, heat and hazard, with user-set weights.
  **The heat values in these demos are invented**, only to show the mechanism.
- `index.html`: an interactive demo (open it in a browser).
- `download_map.py`, `inspect_map.py`, `real_map_test.py`: the real Constanța
  road network from OpenStreetMap, used to check A* against Dijkstra.

## What is measured so far
- On 29 random start/end pairs on the Constanța road graph (3417 intersections),
  A* returned the same cost as Dijkstra every time (29/29) and examined a median of
  451 intersections versus 2236. Small sample, one run: see `real_map_results.txt`.
- No real heat data is integrated yet.

## Run it
    py -m pip install pytest osmnx
    py -m pytest -v
    py download_map.py     # downloads the map into data/ (needs internet)
    py real_map_test.py

## Data and licences
Road network: © OpenStreetMap contributors, ODbL. The downloaded map is not
stored in this repository.

## AI usage
This project is developed with AI assistance (Claude) for architecture, code
and explanations. The authors run, test and review every step.
