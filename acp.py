def countWays(maze):
    m = len(maze)
    n = len(maze[0])

    dp = [[0] * n for _ in range(m)]

    if maze[0][0] == 1:
        return 0

    dp[0][0] = 1

    for i in range(m):
        for j in range(n):
            if maze[i][j] == 1:
                dp[i][j] = 0
            elif i > 0 or j > 0:
                from_top = dp[i-1][j] if i > 0 else 0
                from_left = dp[i][j-1] if j > 0 else 0

                dp[i][j] = from_top + from_left

    return dp[m-1][n-1]


maze = [
    [0, 0, 0],
    [0, 1, 0],
    [0, 0, 0]
]

print("Number of ways:", countWays(maze))