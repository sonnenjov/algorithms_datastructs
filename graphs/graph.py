class graph:
  def __init__(self,directed=False):
    self.directed = directed
    self.adjacency = {}
  
  
  def add_node(self,a):
    if a not in self.adjacency:
      self.adjacency[a] = []
      
      
  def add_edge(self, a, b):
        self.add_node(a)
        self.add_node(b)
        if self.directed:
            # A → B only (one way)
            self.adjacency[a].append(b)
        else:
            # A — B (both ways)
            self.adjacency[a].append(b)
            self.adjacency[b].append(a)
            
            
  def print_adjacency_list(self):
      print("[", end=" ")
      for node,neighbours in self.adjacency.items():
        print(f"{node}:{neighbours}", end=" ")
      print("]")
      
      
  def print_adjacency_matrix(self):
      # get all nodes sorted
      nodes = self.adjacency.keys()
      
      # print header row
      print("  ", end="")
      for node in nodes:
          print(node, end=" ")
      print()
      
      # print each row
      for node in nodes:
          print(node, end=" ")
          for other in nodes:
              if other in self.adjacency[node]:
                  print(1, end=" ")
              else:
                  print(0, end=" ")
          print()
        
      
  def BFS(self):
    pass
  
  
  def DFS(self):
    pass