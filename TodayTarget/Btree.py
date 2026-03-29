import matplotlib.pyplot as plt
import networkx as nx

class BTreeNode:
    def __init__(self, t, leaf=False):
        self.t = t
        self.leaf = leaf
        self.keys = []
        self.children = []

    def insert_non_full(self, key):
        i = len(self.keys) - 1
        if self.leaf:
            self.keys.append(None)
            while i >= 0 and key < self.keys[i]:
                self.keys[i + 1] = self.keys[i]
                i -= 1
            self.keys[i + 1] = key
        else:
            while i >= 0 and key < self.keys[i]:
                i -= 1
            i += 1
            if len(self.children[i].keys) == 2 * self.t - 1:
                self.split_child(i)
                if key > self.keys[i]:
                    i += 1
            self.children[i].insert_non_full(key)

    def split_child(self, i):
        t = self.t
        y = self.children[i]
        z = BTreeNode(t, y.leaf)
        self.children.insert(i + 1, z)
        self.keys.insert(i, y.keys[t - 1])
        z.keys = y.keys[t:]
        y.keys = y.keys[:t - 1]
        if not y.leaf:
            z.children = y.children[t:]
            y.children = y.children[:t]

class BTree:
    def __init__(self, t):
        self.root = BTreeNode(t, True)
        self.t = t

    def insert(self, key):
        root = self.root
        if len(root.keys) == 2 * self.t - 1:
            new_root = BTreeNode(self.t, False)
            new_root.children.insert(0, root)
            new_root.split_child(0)
            i = 0
            if new_root.keys[0] < key:
                i += 1
            new_root.children[i].insert_non_full(key)
            self.root = new_root
        else:
            root.insert_non_full(key)

# Visualization helper
def add_nodes_edges(tree_node, graph, parent_id=None, node_id=[0]):
    this_id = node_id[0]
    label = "|".join(map(str, tree_node.keys)) if tree_node.keys else "[]"
    graph.add_node(this_id, label=label)
    
    if parent_id is not None:
        graph.add_edge(parent_id, this_id)
    
    node_id[0] += 1
    my_id = this_id
    for child in tree_node.children:
        add_nodes_edges(child, graph, my_id, node_id)

# Create and insert
btree = BTree(3)
for key in [10, 20, 5,1,2,4,3,5, 6, 12, 30, 7,33,22,11,21,23,24, 17]:
    btree.insert(key)

# Draw
G = nx.DiGraph()
add_nodes_edges(btree.root, G)
labels = nx.get_node_attributes(G, 'label')
pos = nx.spring_layout(G, seed=42)
plt.figure(figsize=(10, 6))
nx.draw(G, pos, with_labels=True, labels=labels, node_size=2000, node_color='skyblue', font_size=10, font_weight='bold')
plt.title("B-Tree Visualization (t=3)")
plt.show()
