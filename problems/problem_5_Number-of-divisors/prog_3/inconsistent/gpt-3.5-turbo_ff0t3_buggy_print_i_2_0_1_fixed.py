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
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 25/11/2023 - 18:51:10 GMT
# Edit distance: 27

# Experiment performed on: 04/12/2023 - 21:01:12 GMT

# Initial fixed program:
# from math import sqrt
# 
# 
# class Solution:
#     def count_divisors(self, N):
#         s = int(sqrt(N))
#         c = 0
#         for i in range(1, s + 1):
#             if N % i == 0:
#                 print(i)
#                 if i % 3 == 0:
#                     c += 1
#                 if i != N // i and N // i % 3 == 0:
#                     c += 1
#         return c
# 
# 
# 
