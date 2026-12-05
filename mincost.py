class Graph:
    def __init__(self, n):
        self.n = n
        self.edges = {}

    def add(self, u, v, w):
        self.edges[min(u, v), max(u, v)] = w

    def remove(self, u, v):
        self.edges.pop((min(u, v), max(u, v)), None)

    def min_cost(self):
        parent = list(range(self.n))
        size = [1] * self.n

        def find(u):
            while u != parent[u]:
                parent[u] = parent[parent[u]]
                u = parent[u]
            return u

        edges = sorted(self.edges.items(), key=lambda x: x[1])
        cost = 0
        count = 0

        for (u, v), w in edges:
            a = find(u)
            b = find(v)

            if a != b:
                if size[a] < size[b]:
                    a, b = b, a

                parent[b] = a
                size[a] += size[b]
                cost += w
                count += 1

                if count == self.n - 1:
                    break

        if count < self.n - 1:
            return -1

        return cost
