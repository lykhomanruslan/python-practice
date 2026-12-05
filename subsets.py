def subsets(n: int) -> list:
    result = []

    for i in range(1, n + 1):
        previous = result.copy()
        result.append([i])

        for subset in previous:
            result.append(subset + [i])

    return result
