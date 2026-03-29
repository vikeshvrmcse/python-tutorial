from collections import deque
class BreadthFirstSearch:
    def __init__(self, directed=False):
        self.graph={}
        self.directed=directed
    def add_edge(self, linkfirst, linklast):
        if linkfirst not in self.graph:
            self.graph[linkfirst]=[]
        if linklast not in self.graph:
            self.graph[linklast]=[]
        self.graph[linkfirst].append(linklast)
        if not self.directed:
            self.graph[linklast].append(linkfirst)
        
    def bfsTraversal(self,source):
        visited=set()
        traverse=[]
        queue=deque([source])

        while queue:
            vertex=queue.popleft()
            if vertex not in visited:
                visited.add(vertex)
                traverse.append(vertex)
            for adjcent_vertex in self.graph[vertex]:
                if adjcent_vertex not in visited:
                    queue.append(adjcent_vertex)
        print(traverse)
bfs=BreadthFirstSearch(directed=True)
bfs.add_edge('a','b')
bfs.add_edge('a','c')
bfs.add_edge('b','d')
bfs.add_edge('c','d')
bfs.add_edge('d','e')
bfs.bfsTraversal('a')