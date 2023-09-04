class Solution:
    def count_divisors(self, n):
        c = 0
        l = []
        for i in range(1, n + 1):
            if n % i == 0 and i % 3 == 0:
                print(i)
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
# Line 7, column 17: inserted print(i)


# Initial set of fixes:
# Line 14: replace l = [] with c = 0
# Line 15: replace for i in range(1, n+1): with for i in range(1, int(n ** 0.5) + 1):
# Line 16: replace if n % i == 0 and i % 3 == 0: with if n % i == 0:
# Line 17: add if i != n // i and n // i % 3 == 0: after if n % i == 0:
# Line 18: move c += 1 after if n % i == 0:
# Line 19: move c += 1 after if i != n // i and n // i % 3 == 0:

# Set of fixes for the mutation:
# Line 7: replace l = [] with c = 0
# Line 8: replace for i in range(1, n + 1): with for i in range(1, int(n ** 0.5) + 1):
# Line 9: replace if n % i == 0 and i % 3 == 0: with if n % i == 0:
# Line 10: replace print(i) with if i % 3 == 0: c += 1
# Line 11: replace return c with if i != n // i and n // i % 3 == 0: c += 1
# Line 12: add return c

# Reason: The model removed the inserted print statements
