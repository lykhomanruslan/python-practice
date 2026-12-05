class Graph:
    def __init__(self, n):
        self.n = n
        self.graph = [[float("inf")] * n for _ in range(n)]

        for i in range(n):
            self.graph[i][i] = 0

    def add(self, u, v, w):
        self.graph[u][v] = w

    def remove(self, u, v):
        self.graph[u][v] = float("inf")

        if u == v:
            self.graph[u][v] = 0

    def all_paths(self):
        dist = [row[:] for row in self.graph]

        for k in range(self.n):
            for i in range(self.n):
                for j in range(self.n):
                    dist[i][j] = min(
                        dist[i][j],
                        dist[i][k] + dist[k][j]
                    )

        for i in range(self.n):
            for j in range(self.n):
                if dist[i][j] == float("inf"):
                    dist[i][j] = -1

        return dist
