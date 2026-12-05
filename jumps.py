def jumps(n: int, a: int, b: int) -> int:
    dp = [0] * (n + 1)
    dp[0] = 1

    for i in range(1, n + 1):
        if i >= a:
            dp[i] += dp[i - a]
        if i >= b:
            dp[i] += dp[i - b]

    return dp[n]
