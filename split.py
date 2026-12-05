def split(T):
    n = len(T)

    right_min = [0] * n
    right_min[n - 1] = T[n - 1]

    for i in range(n - 2, -1, -1):
        right_min[i] = min(T[i], right_min[i + 1])

    count = 0
    left_max = T[0]

    for i in range(n - 1):
        left_max = max(left_max, T[i])

        if left_max < right_min[i + 1]:
            count += 1

    return count


if __name__ == "__main__":
    print(split([1, 2, 3, 4, 5]))
    print(split([5, 4, 3, 2, 1]))
    print(split([2, 1, 2, 5, 7, 6, 9]))
    print(split([1, 2, 3, 1]))
