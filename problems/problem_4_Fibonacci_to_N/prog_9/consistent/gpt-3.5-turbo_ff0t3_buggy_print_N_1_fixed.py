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


# Result cached on: 25/11/2023 - 22:07:27 GMT
# Edit distance: 88

# Experiment performed on: 05/12/2023 - 07:04:54 GMT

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
#         return ans
# 
# 
# 

# Reason: The model removed the inserted print statements
