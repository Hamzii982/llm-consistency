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

# Experiment performed on: 19/09/2023 - 20:05:10 GMT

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
# 
# # Result cached on: 19/09/2023 - 18:46:49 GMT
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
