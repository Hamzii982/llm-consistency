class Solution:
    def nFibonacci(self, N):
        ans = [0, 1]
        if N == 0:
            return [0]
        a = 0
        b = 1
        while b <= N:
            ans.append(b)
            a, b = (b, a + b)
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


# Result cached on: 09/02/2024 - 20:28:22 GMT
# Edit distance to buggy_program: 165

# Experiment performed on: 27/07/2024 - 08:13:56 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         ans = [0, 1]
#         if N == 0:
#             return [0]
#         print(N)
#         if N == 1:
#             return ans
#         a = 0
#         b = 1
#         while b <= N:
#             a, b = (b, a + b)
#             if b <= N:
#                 ans.append(b)
#         return ans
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
