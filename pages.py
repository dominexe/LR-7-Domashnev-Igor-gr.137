class AdjacencyList:
    def __init__(self):
        self.tree = {}
    def add_node(self, node):
        if node not in self.tree:
            self.tree[node] = []
    def add_edge(self, parent, child):
        self.add_node(parent)
        self.add_node(child)
        self.tree[parent].append(child)
    def get_tree(self):
        return self.tree

class NestedSets:
    def __init__(self):
        self.nodes = {}
    def add_node(self, node, lft, rgt):
        self.nodes[node] = {'lft': lft, 'rgt': rgt}
    def get_all(self):
        return self.nodes

def adjacency_to_nested(adjacency):
    nested = {}
    count = 1
    all_nodes = set(adjacency.keys())
    children = {child for childs in adjacency.values() for child in childs}
    roots = all_nodes - children
    def dfs(node):
        nonlocal count
        lft = count
        count += 1
        for child in adjacency[node]:
            dfs(child)
        rgt = count
        count += 1
        nested[node] = {'lft': lft, 'rgt': rgt}
    for root in roots:
        dfs(root)
    return nested

def nested_to_adjacency(nested):
    adjacency = {node: [] for node in nested}
    nodes = sorted(nested.items(), key=lambda x: x[1]['lft'])
    stack = []
    for node, bounds in nodes:
        while stack and not (stack[-1][1]['lft'] < bounds['lft'] < bounds['rgt'] < stack[-1][1]['rgt']):
            stack.pop()
        if stack:
            adjacency[stack[-1][0]].append(node)
        stack.append((node, bounds))
    return adjacency