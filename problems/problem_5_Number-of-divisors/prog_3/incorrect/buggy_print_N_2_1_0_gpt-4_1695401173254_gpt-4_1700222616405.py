from math import sqrt


class Solution:
    def count_divisors(self, N):
        s = int(sqrt(N))
        c = 0
        for i in range(1, s + 1):
            if N % i == 0 and i % 3 == 0:
                c += 1
            if i != N // i and N // i % 3 == 0:
                print(N)
                c += 1
        return


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Line 11, column 17: inserted print(N)

# Experiment performed on: 22/09/2023 - 16:46:13 GMT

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
#                 print(N)
#             if i != N // i and (N // i) % 3 == 0:
#                 c += 1
#         return c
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
#             if i != N // i and N % (N // i) == 0 and (N // i % 3 == 0):
#                 c += 1
#         return c
# 

# Experiment performed on: 17/11/2023 - 12:03:36 GMT

# Expected output for 10_inp.txt:
# 12

# Actual output:
# None
