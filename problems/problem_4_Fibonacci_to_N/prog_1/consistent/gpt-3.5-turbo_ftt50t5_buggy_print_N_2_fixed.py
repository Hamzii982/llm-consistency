class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1]
        while f2 <= N:
            l.append(f2)
            f1, f2 = (f2, f1 + f2)
        return l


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


# Result cached on: 08/07/2024 - 11:31:43 GMT
# Edit distance to buggy_program: 86

# Experiment performed on: 25/07/2024 - 10:28:21 GMT

# Initial program:
# class Solution:
#     def nFibonacci(self, N):
#         f1 = 0
#         f2 = 1
#         l = [f1]
#         while f2 <= N:
#             l.append(f2)
#             f1, f2 = (f2, f1 + f2)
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

# Reason: The model removed the inserted print statements
