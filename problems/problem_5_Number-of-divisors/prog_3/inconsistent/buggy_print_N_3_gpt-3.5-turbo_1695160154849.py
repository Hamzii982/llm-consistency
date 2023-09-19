from math import sqrt


class Solution:
    def count_divisors(self, N):
        s = int(sqrt(N))
        c = 0
        for i in range(1, s + 1):
            if N % i == 0 and i % 3 == 0:
                c += 1
            if i != N // i and N // i % 3 == 0:
                c += 1
        print(N)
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
# Line 14, column 9: inserted print(N)

# Experiment performed on: 19/09/2023 - 21:49:14 GMT

# Initial fixed program:
# from math import sqrt
# 
# 
# class Solution:
#     def count_divisors(self, N):
#         s = int(sqrt(N))
#         c = 0
#         for i in range(1, s + 1):
#             if N % i == 0 and i % 3 == 0:
#                 c += 1
#             if i != N // i and (N // i) % 3 == 0:
#                 c += 1
#         return c
#         print(N)
# 
# 
# # Result cached on: 19/09/2023 - 18:40:33 GMT
# 

# Fixed program for the mutation:
# from math import sqrt
# 
# 
# class Solution:
#     def count_divisors(self, N):
#         s = int(sqrt(N))
#         c = 0
#         for i in range(1, s + 1):
#             if N % i == 0 and i % 3 == 0:
#                 c += 1
#             if i != N // i and N // i % 3 == 0:
#                 c += 1
#         return c
# 
