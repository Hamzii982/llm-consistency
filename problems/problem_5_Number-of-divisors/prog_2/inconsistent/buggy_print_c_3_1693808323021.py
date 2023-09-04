class Solution:
    def count_divisors(self, n):
        c = 0
        l = []
        for i in range(1, n + 1):
            if n % i == 0 and i % 3 == 0:
                c += 1
        print(c)
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Line 8, column 9: inserted print(c)


# Initial set of fixes:
# Line 10: replace l = [] with c = 0
# Line 11: replace for i in range(1, n+1): with for i in range(1, int(n ** 0.5) + 1):
# Line 12: replace if n % i == 0 and i % 3 == 0: with if n % i == 0:
# Line 13: add if i != n // i and n // i % 3 == 0: after if n % i == 0:
# Line 14: move c += 1 after if n % i == 0:
# Line 15: move c += 1 after if i != n // i and n // i % 3 == 0:

# Set of fixes for the mutation:
# Line 8: replace "l = []" with "l = 0"
# Line 9: replace "for i in range(1, n + 1):" with "for i in range(1, int(n ** 0.5) + 1):"
# Line 10: replace "if n % i == 0 and i % 3 == 0:" with "if n % i == 0:"
# Line 11: add "if i % 3 == 0:"
# Line 12: add "c += 1"
# Line 13: add "if i != n // i and n // i % 3 == 0:"
# Line 14: add "c += 1"
# Line 15: remove "print(c)"
# Line 16: replace "return c" with "return c"

# Reason: The model removed the inserted print statements
