class Solution:
    def count_divisors(self, n):
        c = 0
        l = []
        for i in range(1, n + 1):
            if n % i == 0 and i % 3 == 0:
                c += 1
        print(n)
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
# Line 8, column 9: inserted print(n)


# Initial set of fixes:
# Line 12: replace l = [] with c = 0
# Line 13: replace for i in range(1, n+1): with for i in range(1, int(n ** 0.5) + 1):
# Line 14: replace if n % i == 0 and i % 3 == 0: with if n % i == 0:
# Line 15: add if i != n // i and n // i % 3 == 0: after if n % i == 0:
# Line 16: move c += 1 after if n % i == 0:
# Line 17: move c += 1 after if i != n // i and n // i % 3 == 0:

# Set of fixes for the mutation:
# Line 8: replace "l = []" with "c = 0"
# Line 9: replace "for i in range(1, n + 1):" with "for i in range(1, int(n ** 0.5) + 1):"
# Line 10: replace "if n % i == 0 and i % 3 == 0:" with "if n % i == 0:"
# Line 11: add "if i % 3 == 0:"
# Line 12: replace "c += 1" with "c += 1"
# Line 13: add "if i != n // i and n // i % 3 == 0:"
# Line 14: replace "c += 1" with "c += 1"
# Line 15: replace "print(n)" with "return c"

# Reason: The model removed the inserted print statements
