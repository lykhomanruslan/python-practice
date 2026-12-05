def queen(n, m):
    if m > n:
        return 0

    mask = (1 << n) - 1

    def backtrack(row, cols, diag1, diag2, placed):
        if placed == m:
            return 1

        if row == n or n - row < m - placed:
            return 0

        count = backtrack(
            row + 1, cols,
            (diag1 << 1) & mask, diag2 >> 1, placed
        )

        available = mask & ~(cols | diag1 | diag2)

        while available:
            bit = available & -available
            available -= bit

            count += backtrack(
                row + 1, cols | bit,
                ((diag1 | bit) << 1) & mask,
                (diag2 | bit) >> 1,
                placed + 1
            )

        return count

    return backtrack(0, 0, 0, 0, 0)


if __name__ == "__main__":
    print(queen(4, 4))
    print(queen(4, 2))
    print(queen(6, 4))
    print(queen(7, 2))
    print(queen(8, 8))
