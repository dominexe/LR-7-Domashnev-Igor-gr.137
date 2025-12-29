from pages import *

adj = AdjacencyList()
adj.add_edge(1,2)
adj.add_edge(1,3)
adj.add_edge(2,4)
adj.add_edge(2,5)
adj = adj.get_tree()
print(adj)

nest = NestedSets()
nest.add_node(1, 1, 10)
nest.add_node(2, 2, 7)
nest.add_node(4, 3, 4)
nest.add_node(5, 5, 6)
nest.add_node(3, 8, 9)
nest = nest.get_all()
print(nest)

nested = adjacency_to_nested(adj)
print("Nested Set:")
print(nested)

adj_back = nested_to_adjacency(nest)
print("Adjacency List:")
print(adj_back)