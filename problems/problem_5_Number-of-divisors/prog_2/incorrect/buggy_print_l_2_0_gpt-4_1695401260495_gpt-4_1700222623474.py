class Solution:
    def count_divisors(self, n):
        c = 0
        l = []
        for i in range(1, n + 1):
            print(l)
            if n % i == 0 and i % 3 == 0:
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
# Line 6, column 13: inserted print(l)

# Experiment performed on: 22/09/2023 - 16:47:40 GMT

# Initial fixed program:
# class Solution:
#     def count_divisors(self, n):
#         c = 0
#         l = []
#         for i in range(1, int(n**0.5) + 1):
#             print(l)
#             if n % i == 0:
#                 if i % 3 == 0:
#                     c += 1
#                 if (n // i != i) and (n // i) % 3 == 0:
#                     c += 1
#         return c
# 

# Fixed program for the mutation:
# class Solution:
#     def count_divisors(self, n):
#         c = 0
#         l = []
#         for i in range(1, int(n**0.5) + 1):
#             print(l)
#             if n % i == 0:
#                 if i % 3 == 0:
#                     c += 1
#                 if n // i != i and n // i % 3 == 0:
#                     c += 1
#         return c
# 

# Experiment performed on: 17/11/2023 - 12:03:43 GMT

# Expected output for 13_inp.txt:
# 104

# Actual output: None 
# 

# Reason: timeout
