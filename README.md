# Algorithms & Data Structures (Python)

Interview-ready implementations with tests and a simple CLI runner.

## Includes
- Arrays, linked lists, stacks, queues, graphs
- Sorting (merge/quick/heap), binary search
- Dijkstra, BFS/DFS, Union-Find
- LRU Cache
- Big-O notes per module
- Pytest suite & benchmark script

## Run
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python -m dsa.cli dijkstra sample_graph.json 0
```
