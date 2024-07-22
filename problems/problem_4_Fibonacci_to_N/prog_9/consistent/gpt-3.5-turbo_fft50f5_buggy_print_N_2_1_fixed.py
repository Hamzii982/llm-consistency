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
            while c <= N:
                ans.append(c)
                a, b = (b, c)
                c = a + b
        if N in ans:
            return ans
        else:
            return ans[:-1]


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


# Result cached on: 08/02/2024 - 11:34:21 GMT
# Edit distance to buggy_program: 122

# Experiment performed on: 22/07/2024 - 12:59:30 GMT

# Initial program:
# class Solution:
#     def nFibonacci(self, N):
#         ans = []
#         if N == 0:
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
# # Driver Code Starts
# if __name__ == "__main__":
#     t = int(input())
#     for _ in range(t):
#         N = int(input())
#         ob = Solution()
#         ans = ob.nFibonacci(N)
#         for i in ans:
#             print(i, end=" ")
#         print()
# # Driver Code Ends
# 

# Reason: The model removed the inserted print statements
