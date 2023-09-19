class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        cnt = 1
        for i in range(3, x + 1, 3):
            print(N)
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
# Line 8, column 13: inserted print(N)

# Experiment performed on: 19/09/2023 - 19:59:14 GMT

# Initial fixed program:
# class Solution:
#     def count_divisors(self, N):
#         if N % 3 != 0:
#             return 0
#         x = int(N**0.5)
#         cnt = 1
#         for i in range(3, x + 1, 3):
#             print(N)
#             if N % i == 0:
#                 cnt += 1
#         return cnt
# 
# 
# # Result cached on: 19/09/2023 - 18:39:45 GMT
# 

# Fixed program for the mutation:
# class Solution:
#     def count_divisors(self, N):
#         if N % 3 != 0:
#             return 0
#         x = int(N**0.5)
#         cnt = 1
#         for i in range(3, x + 1, 3):
#             if N % i == 0:
#                 cnt += 1
#         return cnt
# 
