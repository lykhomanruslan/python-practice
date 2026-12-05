def sums(A: list) -> int:
    total = sum(A)
    dp = [False] * (total + 1)
    dp[0] = True

    for x in A:
        for s in range(total, x - 1, -1):
            if dp[s - x]:
                dp[s] = True

    return sum(dp) - 1
