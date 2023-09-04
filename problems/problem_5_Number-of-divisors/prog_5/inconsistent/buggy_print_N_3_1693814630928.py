class Solution:
    def count_divisors(self, N):
        ans = 0
        i = 1
        while i * i <= N:
            if N % i == 0:
                if i % 3 == 0:
                    ans += 1
                elif i != N // i and N // i % 3 == 0:
                    ans += 1
            i += 1
        print(N)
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
# Line 12, column 9: inserted print(N)


# Initial set of fixes:
# Line 11: replace i != N // i and N // i % 3 == 0 with i != N // i and N % i == 0

# Set of fixes for the mutation:
# Line 12: replace "elif i != N // i and N // i % 3 == 0:" with "if i != N // i and N // i % 3 == 0:"
# Line 14: replace "print(N)" with "return ans"

# Reason: The model removed the inserted print statements
