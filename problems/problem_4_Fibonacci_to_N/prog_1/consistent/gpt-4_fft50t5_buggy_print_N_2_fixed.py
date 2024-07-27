class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        while True:
            sum = f1 + f2
            if sum > N:
                break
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


# Result cached on: 04/03/2024 - 11:32:52 GMT
# Edit distance to buggy_program: 66

# Experiment performed on: 27/07/2024 - 08:13:56 GMT

# Initial program:
# class Solution:
#     def nFibonacci(self, N):
#         f1 = 0
#         f2 = 1
#         l = [f1, f2]
#         while True:
#             sum = f1 + f2
#             if sum > N:
#                 break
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

# Reason: The model removed the inserted print statements
