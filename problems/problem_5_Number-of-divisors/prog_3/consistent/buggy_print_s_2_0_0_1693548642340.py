from math import sqrt


class Solution:
    def count_divisors(self, N):
        s = int(sqrt(N))
        c = 0
        for i in range(1, s + 1):
            if N % i == 0 and i % 3 == 0:
                print(s)
                c += 1
            if i != N // i and N // i % 3 == 0:
                c += 1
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
# Line 11, column 17: inserted print(s)


# Initial fixed program:
# class Solution:
# 
#     def count_divisors(self, N):
#         s = int(sqrt(N))
#         c = 0
#         for i in range(1, s + 1):
#             if N % i == 0 and i % 3 == 0:
#                 c += 1
#             if i != N // i and N // i % 3 == 0:
#                 c += 1
#                 print(s)
#         return c

# Fixed program for the mutation:
# class Solution:
# 
#     def count_divisors(self, N):
#         s = int(sqrt(N))
#         c = 0
#         for i in range(1, s + 1):
#             if N % i == 0 and i % 3 == 0:
#                 c += 1
#             if i != N // i and N // i % 3 == 0:
#                 c += 1
#         return c

# Reason: The model removed the inserted print statements
