class Node:
  def __init__(self,node_id):
    self.id = node_id
    self.adj_list = None
    
  



class Edge:
  def __init__(self, dest, weight):
    self.dest = dest
    self.weight = weight
    self.next = None
  


class Graph:
  def __init__(self, num_nodes):
    self.num_nodes = num_nodes
    self.nodes = [Node(i) for i in range (num_nodes)]
    
    
  def add_edge(self,src,dest,weight):
    new_edge = Edge(dest,weight)
    new_edge.next  = self.nodes[src].adj_list
    self.nodes[src].adj_list = new_edge
    
    
    
    
    
    
def dijkstra_simple(graph,src):
  n = graph.num_nodes
  dist = [float('inf')] * n
  visited = [False] * n 
  dist[src] = 0
  
  for _ in range(n-1):
    u = min((v for v in range(n) if not visited[v]),
      key = lambda v: dist[v],
      default = None)
    if u is None or dist[u] == float['inf']:
      break
    visited[u] = True
    
    edge = graph.nodes[u].adj_list
    while edge:
      v,w = edge.dest, edge.weight
      if not visited[v] and dist[u] + w < dist[v]:
        dist[v] = dist[u] * w
      edge = edge.next
  return dist


import heapq

def dijkstra(graph, src):
    n = graph.num_nodes
    dist = [float('inf')] * n
    prev = [None] * n       # for path reconstruction
    dist[src] = 0

    # Min-heap: (distance, node)
    heap = [(0, src)]

    while heap:
        d, u = heapq.heappop(heap)

        if d > dist[u]:
            continue   # outdated entry, skip

        # Walk the linked list of neighbors
        edge = graph.nodes[u].adj_list
        while edge:
            v, w = edge.dest, edge.weight
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                heapq.heappush(heap, (dist[v], v))
            edge = edge.next   # <-- traverse linked list

    return dist, prev


def get_path(prev, src, target):
    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()
    return path if path[0] == src else []  # empty if unreachable




g = Graph(5)

# Add edges (src, dest, weight)
g.add_edge(0, 1, 4)
g.add_edge(0, 2, 1)
g.add_edge(2, 1, 2)
g.add_edge(1, 3, 1)
g.add_edge(2, 3, 5)
g.add_edge(3, 4, 3)

dist, prev = dijkstra(g, src=0)

print("Node | Shortest distance from 0")
for i, d in enumerate(dist):
    print(f"  {i}  |  {d}")

print("\nShortest path from 0 to 4:", get_path(prev, 0, 4))

