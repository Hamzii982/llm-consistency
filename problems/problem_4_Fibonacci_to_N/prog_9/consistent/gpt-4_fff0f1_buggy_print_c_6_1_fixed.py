class Solution:
    def nFibonacci(self, N):
        ans = [0, 1]
        if N == 0:
            return [0]
        if N == 1:
            return ans
        a = 0
        b = 1
        while b <= N:
            a, b = (b, a + b)
            if b <= N:
                ans.append(b)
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


# Result cached on: 09/02/2024 - 20:28:59 GMT

# Experiment performed on: 10/07/2024 - 14:55:59 GMT

# Initial program:
# class Solution:
#     def nFibonacci(self, N):
#         ans = [0, 1]
#         if N == 0:
#             return [0]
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

# Reason: The model removed the inserted print statements
