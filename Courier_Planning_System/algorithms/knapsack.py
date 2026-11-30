def knapsack(parcels, capacity):

    n = len(parcels)

    # Create DP table
    dp = [[0 for j in range(capacity + 1)]
          for i in range(n + 1)]

    # Fill the DP table
    for i in range(1, n + 1):

        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]

        for w in range(capacity + 1):

            # Do not select the current parcel
            dp[i][w] = dp[i - 1][w]

            # Select the parcel if capacity allows
            if weight <= w:

                include = value + dp[i - 1][w - weight]
                exclude = dp[i - 1][w]

                dp[i][w] = max(include, exclude)

    # Find selected parcels using backtracking
    selected_parcels = []
    w = capacity

    for i in range(n, 0, -1):

        if dp[i][w] != dp[i - 1][w]:

            selected_parcels.append(parcels[i - 1])

            w = w - parcels[i - 1]["weight"]

    # Restore the original sorted order
    selected_parcels.reverse()

    total_weight = sum(p["weight"] for p in selected_parcels)
    total_value = dp[n][capacity]

    return selected_parcels, total_weight, total_value, dp
