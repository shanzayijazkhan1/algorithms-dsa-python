import json, sys
from .graphs import dijkstra

def main():
    if len(sys.argv) < 4:
        print("Usage: python -m dsa.cli dijkstra <graph.json> <start>")
        sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "dijkstra":
        with open(sys.argv[2]) as f:
            adj_w = {int(k): v for k, v in json.load(f).items()}
        start = int(sys.argv[3])
        print(dijkstra(adj_w, start))
    else:
        print("Unknown command:", cmd)

if __name__ == "__main__":
    main()
