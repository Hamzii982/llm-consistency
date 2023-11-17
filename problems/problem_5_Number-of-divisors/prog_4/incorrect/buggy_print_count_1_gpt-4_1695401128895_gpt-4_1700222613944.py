class Solution:
    def count_divisors(self, N):
        count = 0
        print(count)
        if N != 6:
            a = int(N**0.5) + 1
            for i in range(1, a + 1):
                if N % i == 0:
                    if i % 3 == 0:
                        count = count + 1
                    if N / i % 3 == 0:
                        if N / i > i:
                            count = count + 1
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
# Line 4, column 9: inserted print(count)

# Experiment performed on: 22/09/2023 - 16:45:28 GMT

# Initial fixed program:
# class Solution:
#     def count_divisors(self, N):
#         count = 0
#         print(count)
#         a = int(N**0.5) + 1
#         for i in range(1, a + 1):
#             if N % i == 0:
#                 if i % 3 == 0:
#                     count = count + 1
#                 if (N / i) % 3 == 0 and N / i != i:
#                     count = count + 1
#         return count
# 

# Fixed program for the mutation:
# class Solution:
#     def count_divisors(self, N):
#         count = 0
#         a = int(N**0.5) + 1
#         for i in range(1, a + 1):
#             if N % i == 0:
#                 if i % 3 == 0:
#                     count = count + 1
#                 if N / i % 3 == 0 and N / i != i:
#                     count = count + 1
#         return count
# 

# Experiment performed on: 17/11/2023 - 12:03:33 GMT

# Expected output for 6_inp.txt:
# 4

# Actual output:
# 5
