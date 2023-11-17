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

# Experiment performed on: 19/09/2023 - 18:42:00 GMT

# Initial fixed program:
# class Solution:
#     def count_divisors(self, n):
#         c = 0
#         for i in range(1, int(n**0.5) + 1):
#             if n % i == 0:
#                 if i % 3 == 0:
#                     c += 1
#                 if i != n // i and (n // i) % 3 == 0:
#                     c += 1
#         return c
# 

# Fixed program for the mutation:
# class Solution:
#     def count_divisors(self, n):
#         c = 0
#         for i in range(1, int(n**0.5) + 1):
#             if n % i == 0:
#                 if i % 3 == 0:
#                     c += 1
#                 if i != n // i and (n // i) % 3 == 0:
#                     c += 1
#         return c
# 

# Reason: The model removed the inserted print statements
# The fixes for the initial program are invalid and cannot be used to validate the mutation

# Experiment performed on: 17/11/2023 - 11:56:45 GMT

# Expected output for 13_inp.txt:
# 104

# Actual output: None 
# 

# Reason: timeout
