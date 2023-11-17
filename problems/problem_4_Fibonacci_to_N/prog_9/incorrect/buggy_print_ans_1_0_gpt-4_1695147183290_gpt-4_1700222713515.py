class Solution:
    def nFibonacci(self, N):
        ans = []
        if N == 0:
            print(ans)
            ans.append(0)
        if N == 1:
            ans.append(0)
            ans.append(1)
            ans.append(1)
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
# Line 5, column 13: inserted print(ans)

# Experiment performed on: 19/09/2023 - 18:13:03 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         ans = []
#         if N == 0:
#             print(ans)
#             return ans
#         ans.append(0)
#         if N == 1:
#             ans.append(1)
#             return ans
#         ans.append(1)
#         a = 1
#         b = 1
#         c = a + b
#         while c <= N:
#             ans.append(c)
#             a, b = b, c
#             c = a + b
#         return ans
# 

# Fixed program for the mutation:
# class Solution:
#     def nFibonacci(self, N):
#         ans = []
#         if N == 0:
#             ans.append(0)
#             return ans
#         if N == 1:
#             ans.append(0)
#             ans.append(1)
#             return ans
#         ans.append(0)
#         ans.append(1)
#         a = 1
#         b = 1
#         c = a + b
#         while c <= N:
#             ans.append(c)
#             a, b = (b, c)
#             c = a + b
#         return ans
# 

# Experiment performed on: 17/11/2023 - 12:05:13 GMT

# Expected output for 2_inp.txt:
# 0 1 1 2 3 5

# Actual output:
# 2 3 5
