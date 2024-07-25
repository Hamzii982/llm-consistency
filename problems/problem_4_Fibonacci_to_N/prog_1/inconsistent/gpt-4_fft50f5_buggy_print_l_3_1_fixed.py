class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        while True:
            sum = f1 + f2
            if sum > N:
                break
            print(l)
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


# Result cached on: 04/03/2024 - 11:33:01 GMT
# Edit distance to buggy_program: 56

# Experiment performed on: 25/07/2024 - 10:28:21 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         f1 = 0
#         f2 = 1
#         l = [f1, f2]
#         while True:
#             sum = f1 + f2
#             print(l)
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
