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
            print(ans)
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
# Line 12, column 13: inserted print(ans)

# Experiment performed on: 22/09/2023 - 19:47:36 GMT

# Initial set of fixes:
# Line 10: remove "elif i != N // i and N // i % 3 == 0:"

# Set of fixes for the mutation:
# Line 12: remove print(ans)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:57:15 GMT

# Expected output for 7_inp.txt:
# 4

# Actual output:
# 3
