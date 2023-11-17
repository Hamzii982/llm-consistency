class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        cnt = 1
        print(cnt)
        for i in range(3, x + 1, 3):
            if N % i == 0:
                cnt += 1
        return cnt


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Line 7, column 9: inserted print(cnt)

# Experiment performed on: 22/09/2023 - 15:37:26 GMT

# Initial set of fixes:
# Line 1: remove class Solution:
# Line 2: remove def count_divisors(self, N):
# Line 3: remove if N % 3 != 0:
# Line 4: remove return 0
# Line 5: remove x = int(N**0.5)
# Line 6: remove cnt = 1
# Line 8: remove for i in range(3, x + 1, 3):
# Line 9: remove if N % i == 0:
# Line 10: remove cnt += 1
# Line 11: remove return cnt

# Set of fixes for the mutation:
# Line 7: remove print(cnt)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:56:26 GMT

# Expected output for 10_inp.txt:
# 12

# Actual output:
# 6
