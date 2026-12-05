def salesman(city_map: list):
    n = len(city_map)
    if n == 0:
        return []
    if n == 1:
        return [0, 0]

    best_cost = float('inf')
    best_path = []
    path = [0]
    seen = {}

    def search(current, remaining, cost):
        nonlocal best_cost, best_path

        if not remaining:
            total = cost + city_map[current][0]
            if total < best_cost:
                best_cost = total
                best_path = path + [0]
            return

        state = (current, remaining)
        if cost >= seen.get(state, float('inf')):
            return
        seen[state] = cost

        cities = [
            i for i in range(1, n)
            if remaining & (1 << i)
        ]

        # Calculate the lower bound
        outgoing = min(city_map[current][j] for j in cities)
        incoming = min(city_map[i][0] for i in cities)

        for i in cities:
            outgoing += min(
                city_map[i][j]
                for j in cities + [0] if j != i
            )
            incoming += min(
                city_map[j][i]
                for j in cities + [current] if j != i
            )

        if cost + max(outgoing, incoming) >= best_cost:
            return

        # Visit the closest cities first
        for city in sorted(cities, key=lambda j: city_map[current][j]):
            path.append(city)
            search(
                city,
                remaining ^ (1 << city),
                cost + city_map[current][city]
            )
            path.pop()

    search(0, ((1 << n) - 1) ^ 1, 0)
    return best_path
