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
                else:
                    print(ans)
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
# Line 10, column 21: inserted print(ans)


# Initial set of fixes:
# Line 12: replace i != N // i and N // i % 3 == 0 with i != N // i and N % i == 0

# Set of fixes for the mutation:
# Line 10: replace "elif i != N // i and N // i % 3 == 0:" with "if i != N // i and N // i % 3 == 0:"
# Line 12: replace "else:" with "if i % 3 != 0:"
# Line 13: add "ans += 1" after "if i % 3 != 0:"
# Line 14: move "print(ans)" after "i += 1"

# Reason: The model removed the inserted print statements
