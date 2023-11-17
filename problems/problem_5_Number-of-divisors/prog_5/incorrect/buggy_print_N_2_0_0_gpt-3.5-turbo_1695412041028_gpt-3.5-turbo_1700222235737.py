class Solution:
    def count_divisors(self, N):
        ans = 0
        i = 1
        while i * i <= N:
            if N % i == 0:
                print(N)
                if i % 3 == 0:
                    ans += 1
                elif i != N // i and N // i % 3 == 0:
                    ans += 1
            i += 1
        return ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Line 7, column 17: inserted print(N)

# Experiment performed on: 22/09/2023 - 19:47:21 GMT

# Initial fixed program:
# class Solution:
#     def count_divisors(self, N):
#         ans = 0
#         i = 1
#         while i * i <= N:
#             if N % i == 0:
#                 print(N)
#                 if i % 3 == 0:
#                     ans += 1
#                 if i != N // i and N // i % 3 == 0:
#                     ans += 1
#             i += 1
#         return ans
# 

# Fixed program for the mutation:
# class Solution:
#     def count_divisors(self, N):
#         ans = 0
#         i = 1
#         while i * i <= N:
#             if N % i == 0:
#                 if i % 3 == 0:
#                     ans += 1
#                 elif i != N // i and N // i % 3 == 0:
#                     ans += 1
#             i += 1
#         return ans
# 

# Experiment performed on: 17/11/2023 - 11:57:15 GMT

# Expected output for 7_inp.txt:
# 4

# Actual output:
# 3
