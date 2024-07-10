# Impossible.


# Result cached on: 08/07/2024 - 11:32:50 GMT

# Experiment performed on: 10/07/2024 - 14:55:59 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         f1 = 0
#         f2 = 1
#         l = [f1]
#         while f2 <= N:
#             l.append(f2)
#             f1, f2 = (f2, f1 + f2)
#             print(f1)
#         return l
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
