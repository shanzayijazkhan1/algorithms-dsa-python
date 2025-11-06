from collections import defaultdict, deque
import heapq

def bfs(adj, start):
    q, seen, order = deque([start]), {start}, []
    while q:
        v = q.popleft()
        order.append(v)
        for w in adj[v]:
            if w not in seen:
                seen.add(w); q.append(w)
    return order

def dijkstra(adj_w, start):
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        d, v = heapq.heappop(pq)
        if d != dist.get(v, float('inf')):
            continue
        for w, w_cost in adj_w.get(v, []):
            nd = d + w_cost
            if nd < dist.get(w, float('inf')):
                dist[w] = nd
                heapq.heappush(pq, (nd, w))
    return dist
