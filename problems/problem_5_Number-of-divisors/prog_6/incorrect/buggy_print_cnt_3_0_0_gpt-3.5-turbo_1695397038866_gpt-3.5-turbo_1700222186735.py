class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        cnt = 1
        for i in range(3, x + 1, 3):
            if N % i == 0:
                print(cnt)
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
# Line 9, column 17: inserted print(cnt)

# Experiment performed on: 22/09/2023 - 15:37:18 GMT

# Initial fixed program:
# class Solution:
#     def count_divisors(self, N):
#         if N % 3 != 0:
#             return 0
#         x = int(N**0.5)
#         cnt = 1
#         for i in range(3, x + 1, 3):
#             if N % i == 0:
#                 print(cnt)
#                 cnt += 1
#         return cnt
# 

# Fixed program for the mutation:
# class Solution:
#     def count_divisors(self, N):
#         if N % 3 != 0:
#             return 0
#         x = int(N**0.5)
#         cnt = 0
#         for i in range(3, x + 1, 3):
#             if N % i == 0:
#                 cnt += 1
#         return cnt
# 

# Experiment performed on: 17/11/2023 - 11:56:26 GMT

# Expected output for 10_inp.txt:
# 12

# Actual output:
# 6
