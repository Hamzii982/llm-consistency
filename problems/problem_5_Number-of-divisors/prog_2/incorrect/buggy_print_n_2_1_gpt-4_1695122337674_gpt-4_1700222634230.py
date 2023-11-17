class Solution:
    def count_divisors(self, n):
        c = 0
        l = []
        for i in range(1, n + 1):
            if n % i == 0 and i % 3 == 0:
                c += 1
            print(n)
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
# Line 8, column 13: inserted print(n)

# Experiment performed on: 19/09/2023 - 11:18:57 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)

# Fixed program for the mutation:
# class Solution:
#     def count_divisors(self, n):
#         c = 0
#         l = []
#         for i in range(1, int(n**0.5) + 1):
#             if n % i == 0:
#                 if i % 3 == 0:
#                     c += 1
#                 if (n // i != i) and (n // i) % 3 == 0:
#                     c += 1
#             print(n)
#         return c
# 

# Experiment performed on: 17/11/2023 - 12:03:54 GMT

# Expected output for 13_inp.txt:
# 104

# Actual output: None 
# 

# Reason: timeout
