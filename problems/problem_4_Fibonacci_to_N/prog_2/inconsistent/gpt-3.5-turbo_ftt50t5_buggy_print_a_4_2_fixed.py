# Impossible.


# Result cached on: 08/07/2024 - 11:35:29 GMT
# Edit distance to buggy_program: nan

# Experiment performed on: 22/07/2024 - 12:59:30 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, n):
#         k = [0, 1]
#         a = 0
#         b = 1
#         c = 0
#         while c <= n:
#             c = a + b
#             a = b
#             print(a)
#             b = c
#             k.append(c)
#         return k[:-1] if k[-1] > n else k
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
