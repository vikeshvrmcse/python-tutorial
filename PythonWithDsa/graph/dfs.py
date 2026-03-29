class DepthFirstSearch:
    def __init__(self, directed=False):
        self.graph={}
        self.directed=directed
    def add_edge(self, linkstart, linklast):
        if linkstart not in self.graph:
            self.graph[linkstart]=[]
        if linklast not in self.graph:
            self.graph[linklast]=[]
        self.graph[linkstart].append(linklast)
        if not self.directed:
            self.graph[linklast].append(linkstart)
    def dfs_recursive(self,source, visited=None, travers=None):
        if visited is None:
            visited=set()
        if travers is None:
            travers=[]
        visited.add(source)
        travers.append(source)

        for dfs in self.graph[source]:
            if dfs not in visited:
                self.dfs_recursive(dfs, visited, travers)
        return travers
    def dfs_iterative(self,source):
        self.visited=set()
        self.travers=[]
        self.stack=[source]
        while self.stack:
            data=self.stack.pop()
            if data not in self.visited:
                self.visited.add(data)
                self.travers.append(data)
            for var in self.graph[data]:
                if var not in self.visited:
                    self.stack.append(var)
        return self.travers
dfs = DepthFirstSearch(directed=True)
dfs.add_edge('a','b')
dfs.add_edge('a','c')
dfs.add_edge('b','d')
dfs.add_edge('c','d')
dfs.add_edge('d','e')
val=dfs.dfs_iterative('a')
print(val)        