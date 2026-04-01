from graph import graph


def main():
  graph_new = graph(directed=False)
  graph_new.add_edge(0,5)
  graph_new.add_edge(0,2)
  graph_new.add_edge(2,3)
  graph_new.add_edge(4,3)
  graph_new.add_edge(6,3)
  graph_new.add_edge(2,6)
  graph_new.add_edge(3,5)
  print(graph_new.adjacency, end="\n\n\n")
  graph_new.print_adjacency_list()
  graph_new.print_adjacency_matrix()

  
if __name__ == "__main__":
  main()