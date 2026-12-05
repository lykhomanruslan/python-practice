class Graph:
    def __init__(self, n):
        self.n = n
        self.graph = [set() for _ in range(n)]

    def add(self, u, v):
        self.graph[u].add(v)
        self.graph[v].add(u)

    def remove(self, u, v):
        self.graph[u].discard(v)
        self.graph[v].discard(u)

    def subgraphs(self):
        visited = set()
        count = 0

        for vertex in range(self.n):
            if vertex not in visited:
                count += 1
                stack = [vertex]
                visited.add(vertex)

                while stack:
                    u = stack.pop()

                    for v in self.graph[u]:
                        if v not in visited:
                            visited.add(v)
                            stack.append(v)

        return count
