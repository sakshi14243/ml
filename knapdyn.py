# 0-1 Knapsack Problem using Dynamic Programming

def knapsack(W, weights, values, n):
    # Create a DP table to store maximum value for each capacity
    dp = [[0 for x in range(W + 1)] for x in range(n + 1)]

    # Build the table in bottom-up manner
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if weights[i - 1] <= w:
                # Include the item or exclude it and take the maximum value
                dp[i][w] = max(values[i - 1] + dp[i - 1][w - weights[i - 1]], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]

    # The bottom-right cell contains the result
    return dp[n][W]


# ---- User Input Section ----
n = int(input("Enter number of items: "))
values = []
weights = []

for i in range(n):
    print(f"\nItem {i + 1}:")
    values.append(int(input("Enter value: ")))
    weights.append(int(input("Enter weight: ")))

W = int(input("\nEnter maximum capacity of knapsack: "))

# ---- Compute Result ----
max_value = knapsack(W, weights, values, n)
print("\nMaximum value that can be obtained =", max_value)
