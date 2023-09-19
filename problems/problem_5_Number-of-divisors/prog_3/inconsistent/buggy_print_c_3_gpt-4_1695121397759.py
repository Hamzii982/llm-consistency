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
        print(c)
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
# Line 14, column 9: inserted print(c)

# Experiment performed on: 19/09/2023 - 11:03:17 GMT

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
#         print(c)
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
#             if N % i == 0:
#                 if i % 3 == 0:
#                     c += 1
#                 if i != N // i and N // i % 3 == 0:
#                     c += 1
#         return c
# 
