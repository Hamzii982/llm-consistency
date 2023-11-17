class Solution:
    def nFibonacci(self, N):
        ans = []
        if N == 0:
            ans.append(0)
        if N == 1:
            ans.append(0)
            ans.append(1)
            ans.append(1)
            print(ans)
        a = 1
        b = 1
        c = a + b
        while c <= N:
            ans.append(c)
            a, b = (b, c)
            c = a + b
        return ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        ans = ob.nFibonacci(N)
        for i in ans:
            print(i, end=" ")
        print()
# Driver Code Ends


# Mutations:
# Line 10, column 13: inserted print(ans)

# Experiment performed on: 22/09/2023 - 21:15:35 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         ans = []
#         if N == 0:
#             ans.append(0)
#         elif N == 1:
#             ans.append(0)
#             ans.append(1)
#         else:
#             print(ans)
#             ans.append(0)
#             ans.append(1)
#             a = 0
#             b = 1
#             c = a + b
#             while c <= N:
#                 ans.append(c)
#                 a, b = b, c
#                 c = a + b
#         return ans
# 

# Fixed program for the mutation:
# class Solution:
#     def nFibonacci(self, N):
#         ans = []
#         if N == 0:
#             ans.append(0)
#         if N == 1:
#             ans.append(0)
#             ans.append(1)
#             ans.append(1)
#         a = 1
#         b = 1
#         c = a + b
#         while c <= N:
#             ans.append(c)
#             a, b = (b, c)
#             c = a + b
#         return ans
# 

# Experiment performed on: 17/11/2023 - 11:58:27 GMT

# Expected output for 2_inp.txt:
# 0 1 1 2 3 5

# Actual output:
# 2 3 5
