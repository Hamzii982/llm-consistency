class Solution:
    def count_divisors(self, n):
        c = 0
        l = []
        for i in range(1, n + 1):
            print(l)
            if n % i == 0 and i % 3 == 0:
                c += 1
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
# Line 6, column 13: inserted print(l)


# Initial set of fixes:
# Line 9: replace l = [] with c = 0
# Line 10: replace for i in range(1, n+1): with for i in range(1, int(n ** 0.5) + 1):
# Line 11: replace if n % i == 0 and i % 3 == 0: with if n % i == 0:
# Line 12: add if i != n // i and n // i % 3 == 0: after if n % i == 0:
# Line 13: move c += 1 after if n % i == 0:
# Line 14: move c += 1 after if i != n // i and n // i % 3 == 0:

# Set of fixes for the mutation:
# Line 6: replace "l = []" with "l = [1]"
# Line 7: replace "for i in range(1, n + 1):" with "for i in range(2, int(n ** 0.5) + 1):"
# Line 8: replace "print(l)" with "if n % i == 0 and i % 3 == 0: c += 1"
# Line 9: replace "return c" with "return c * 2"

# Reason: The model removed the inserted print statements
