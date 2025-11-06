from dsa.graphs import bfs, dijkstra

def test_bfs():
    adj = {0:[1,2],1:[2],2:[3],3:[]}
    assert bfs(adj, 0) == [0,1,2,3]

def test_dijkstra():
    adj = {0:[(1,2),(2,5)],1:[(2,1)],2:[]}
    assert dijkstra(adj, 0) == {0:0,1:2,2:3}
