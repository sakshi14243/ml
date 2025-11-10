# Fractional Knapsack Problem using Greedy Method

# Function to calculate maximum value
def fractional_knapsack(capacity, weights, values, n):
    # Calculate value/weight ratio for each item
    ratio = []
    for i in range(n):
        ratio.append(values[i] / weights[i])

    # Combine all data: (ratio, value, weight)
    items = list(zip(ratio, values, weights))
    
    # Sort items by ratio in descending order
    items.sort(reverse=True)

    total_value = 0.0
    selected_items = []

    for r, v, w in items:
        if capacity >= w:
            # Take full item
            total_value += v
            capacity -= w
            selected_items.append((v, w, 1.0))  # 100% of item taken
        else:
            # Take fractional part
            fraction = capacity / w
            total_value += v * fraction
            selected_items.append((v, w, fraction))
            break  # Knapsack full

    return total_value, selected_items


# ---- User Input ----
n = int(input("Enter number of items: "))

values = []
weights = []

for i in range(n):
    print(f"\nItem {i + 1}:")
    values.append(float(input("Enter value: ")))
    weights.append(float(input("Enter weight: ")))

capacity = float(input("\nEnter capacity of knapsack: "))

# ---- Compute ----
max_value, selected_items = fractional_knapsack(capacity, weights, values, n)

print("\nItems selected (value, weight, fraction taken):")
for item in selected_items:
    print(f"Value: {item[0]}, Weight: {item[1]}, Fraction: {item[2]*100:.2f}%")

print(f"\nMaximum value in knapsack = {max_value:.2f}")



