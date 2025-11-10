# Recursive Fibonacci with step counter
def fibonacci_recursive(n, steps):
    steps[0] += 1  # Count this function call
    if n <= 1:
        return n
    else:
        return fibonacci_recursive(n - 1, steps) + fibonacci_recursive(n - 2, steps)


# Iterative (non-recursive) Fibonacci with step counter
def fibonacci_iterative(n):
    steps = 0
    if n <= 1:
        steps += 1
        return n, steps
    a, b = 0, 1
    for i in range(2, n + 1):
        steps += 1
        a, b = b, a + b
    return b, steps


# Main program
n = int(input("Enter the position (n) to find the Fibonacci number: "))

# Recursive approach
steps_recursive = [0]  # Using list to make it mutable inside function
fib_rec = fibonacci_recursive(n, steps_recursive)

# Iterative approach
fib_iter, steps_iter = fibonacci_iterative(n)

print("\n--- Recursive Approach ---")
print(f"Fibonacci({n}) = {fib_rec}")
print(f"Steps taken (function calls): {steps_recursive[0]}")

print("\n--- Iterative Approach ---")
print(f"Fibonacci({n}) = {fib_iter}")
print(f"Steps taken (loop iterations): {steps_iter}")
