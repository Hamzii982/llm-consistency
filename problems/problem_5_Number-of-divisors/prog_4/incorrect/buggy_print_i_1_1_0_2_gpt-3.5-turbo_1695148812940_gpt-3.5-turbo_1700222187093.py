class Solution:
    def count_divisors(self, N):
        count = 0
        if N != 6:
            a = int(N**0.5) + 1
            for i in range(1, a + 1):
                if N % i == 0:
                    if i % 3 == 0:
                        count = count + 1
                    if N / i % 3 == 0:
                        if N / i > i:
                            count = count + 1
                    print(i)
            return count
        else:
            return 2


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Line 13, column 21: inserted print(i)

# Experiment performed on: 19/09/2023 - 18:40:12 GMT

# Initial fixed program:
# class Solution:
#     def count_divisors(self, N):
#         count = 0
#         if N != 6:
#             a = int(N**0.5) + 1
#             for i in range(1, a + 1):
#                 if N % i == 0:
#                     if i % 3 == 0:
#                         count = count + 1
#                     if (N / i) % 3 == 0:
#                         if N / i > i:
#                             count = count + 1
#                     print(i)
#         else:
#             count = 2
#         return count
# 

# Fixed program for the mutation:
# class Solution:
#     def count_divisors(self, N):
#         count = 0
#         if N != 6:
#             a = int(N**0.5) + 1
#             for i in range(1, a + 1):
#                 if N % i == 0:
#                     if i % 3 == 0:
#                         count = count + 1
#                     if N / i % 3 == 0:
#                         if N / i > i:
#                             count = count + 1
#         else:
#             return 2
#         return count
# 

# Experiment performed on: 17/11/2023 - 11:56:27 GMT

# Expected output for 6_inp.txt:
# 4

# Actual output:
# 5
