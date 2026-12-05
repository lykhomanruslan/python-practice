def changes(A):
    count = 0
    i = 1

    while i < len(A):
        if A[i] == A[i - 1]:
            count += 1
            i += 2
        else:
            i += 1

    return count


if __name__ == "__main__":
    print(changes([1, 1, 2, 2, 2]))
    print(changes([1, 2, 3, 4, 5]))
    print(changes([1, 1, 1, 1, 1]))
