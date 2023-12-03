class Solution:
    def nFibonacci(self, N):
        ans = []
        if N == 0:
            ans.append(0)
        elif N == 1:
            ans.append(0)
            ans.append(1)
        else:
            ans.append(0)
            ans.append(1)
            a = 0
            b = 1
            c = a + b
            while c < N:
                ans.append(c)
                a, b = (b, c)
                c = a + b
            if c == N:
                ans.append(c)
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


# Result cached on: 02/12/2023 - 09:35:28 GMT
# Edit distance: 141

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         ans = []
#         if N == 0:
#             print(ans)
#             ans.append(0)
#         elif N == 1:
#             ans.append(0)
#             ans.append(1)
#         else:
#             ans.append(0)
#             ans.append(1)
#             a = 0
#             b = 1
#             c = a + b
#             while c <= N:
#                 ans.append(c)
#                 a, b = (b, c)
#                 c = a + b
#         if N in ans:
#             return ans
#         else:
#             return ans[:-1]
# 
# 
# 
