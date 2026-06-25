def knapsack(tasks, mechanic_hours):

    n = len(tasks)

    dp = [[0] * (mechanic_hours + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):

        duration = tasks[i - 1]["Duration"]
        impact = tasks[i - 1]["Impact"]   # <-- Changed

        for h in range(mechanic_hours + 1):

            if duration <= h:

                dp[i][h] = max(
                    impact + dp[i - 1][h - duration],
                    dp[i - 1][h]
                )

            else:
                dp[i][h] = dp[i - 1][h]

    selected = []

    h = mechanic_hours

    for i in range(n, 0, -1):

        if dp[i][h] != dp[i - 1][h]:

            selected.append(tasks[i - 1])

            h -= tasks[i - 1]["Duration"]

    selected.reverse()

    return selected