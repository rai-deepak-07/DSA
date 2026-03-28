# Fibonacci number using Dynamic Programming

# Time Complexity: O(n)
# Space Complexity: O(n)

def fib(n):
    if n < 0:
        print("Input should be a non-negative integer.")
        exit()
    if n == 0:
        return 0
    dp = [0]*(n+1)      # [0, 0, 0, 0, 0, 0]
    dp[1] = 1           # [0, 1, 0, 0, 0, 0]
    for i in range(2, n+1):
        dp[i] = dp[i-1] + dp[i-2]       # [0, 1, 1, 0, 0, 0] [0, 1, 1, 2, 0, 0] [0, 1, 1, 2, 0, 0] [0, 1, 1, 2, 3, 0] [0, 1, 1, 2, 3, 5]
    return dp

n = int(input("Enter the value of n: "))
seq = fib(n)
print(*seq)