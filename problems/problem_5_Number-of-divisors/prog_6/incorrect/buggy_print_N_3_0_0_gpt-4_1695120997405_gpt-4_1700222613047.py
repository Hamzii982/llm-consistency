class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        cnt = 1
        for i in range(3, x + 1, 3):
            if N % i == 0:
                print(N)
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
# Line 9, column 17: inserted print(N)

# Experiment performed on: 19/09/2023 - 10:56:37 GMT

# Initial fixed program:
# class Solution:
#     def count_divisors(self, N):
#         x = int(N**0.5)
#         cnt = 0
#         for i in range(1, x + 1):
#             if N % i == 0:
#                 if i % 3 == 0:
#                     cnt += 1
#                 if N // i != i and N // i % 3 == 0:
#                     cnt += 1
#         return cnt
# 

# Fixed program for the mutation:
# class Solution:
#     def count_divisors(self, N):
#         x = int(N**0.5)
#         cnt = 0
#         for i in range(1, x + 1):
#             if N % i == 0:
#                 if i % 3 == 0:
#                     cnt += 1
#                 if N // i != i and N // i % 3 == 0:
#                     cnt += 1
#         return cnt
# 

# Reason: The model removed the inserted print statements
# The fixes for the initial program are invalid and cannot be used to validate the mutation

# Experiment performed on: 17/11/2023 - 12:03:33 GMT

# Expected output for 10_inp.txt:
# 12

# Actual output:
# 6
