class Solution:
    def count_divisors(self, N):
        ans = 0
        i = 1
        print(ans)
        while i * i <= N:
            if N % i == 0:
                if i % 3 == 0:
                    ans += 1
                elif i != N // i and N // i % 3 == 0:
                    ans += 1
            i += 1
        return ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Line 5, column 9: inserted print(ans)


# Initial set of fixes:
# Line 13: replace i != N // i and N // i % 3 == 0 with i != N // i and N % i == 0

# Set of fixes for the mutation:
# Line 5: add "ans = 0" after "def count_divisors(self, N):"
# Line 7: replace "print(ans)" with "ans = 0"
# Line 12: replace "elif i != N // i and N // i % 3 == 0:" with "if i != N // i and N // i % 3 == 0:"

# Reason: The model removed the inserted print statements
