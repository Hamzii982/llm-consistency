class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        print(N)
        l = [f1, f2]
        while f2 <= N:
            sum = f1 + f2
            if sum <= N:
                l.append(sum)
            f1 = f2
            f2 = sum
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


# Result cached on: 15/07/2024 - 14:06:00 GMT
# Edit distance to buggy_program: 44

# Experiment performed on: 27/07/2024 - 08:13:57 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         f1 = 0
#         f2 = 1
#         print(N)
#         l = [f1, f2]
#         while f2 + f1 <= N:
#             sum = f1 + f2
#             l.append(sum)
#             f1 = f2
#             f2 = sum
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
