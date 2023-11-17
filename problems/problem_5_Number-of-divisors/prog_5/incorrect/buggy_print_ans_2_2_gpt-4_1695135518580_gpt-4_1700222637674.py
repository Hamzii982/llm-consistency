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

# Experiment performed on: 19/09/2023 - 14:58:38 GMT

# Fixed program:
# class Solution:
#     def count_divisors(self, N):
#         ans = 0
#         i = 1
#         while i * i <= N:
#             if N % i == 0:
#                 if i % 3 == 0:
#                     ans += 1
#                 if i != N // i and N // i % 3 == 0:
#                     ans += 1
#             i += 1
#         return ans
# 

# Set of fixes:
# Line 9: replace "elif i != N // i and N // i % 3 == 0:" with "if i != N // i and N // i % 3 == 0:"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:03:57 GMT

# Expected output for 7_inp.txt:
# 4

# Actual output:
# 3
