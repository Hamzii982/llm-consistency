class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        for i in range(1, N + 1):
            sum = f1 + f2
            l.append(sum)
            print(f1)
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


# Mutations:
# Line 9, column 13: inserted print(f1)

# Experiment performed on: 19/09/2023 - 18:20:31 GMT

# Initial fixed program:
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

# Fixed program for the mutation:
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

# Reason: The model removed the inserted print statements
# The fixes for the initial program are invalid and cannot be used to validate the mutation

# Experiment performed on: 17/11/2023 - 12:05:15 GMT

# Expected output for 2_inp.txt:
# 0 1 1 2 3 5

# Actual output:
# 0 1 1 2 3 5 8
