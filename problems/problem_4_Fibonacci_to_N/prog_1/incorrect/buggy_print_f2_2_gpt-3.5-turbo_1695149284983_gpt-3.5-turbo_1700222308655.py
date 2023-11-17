class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        print(f2)
        l = [f1, f2]
        for i in range(1, N + 1):
            sum = f1 + f2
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


# Mutations:
# Line 5, column 9: inserted print(f2)

# Experiment performed on: 19/09/2023 - 18:48:04 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         f1 = 0
#         f2 = 1
#         print(f2)
#         l = [f1, f2]
#         for i in range(1, N):
#             sum = f1 + f2
#             l.append(sum)
#             f1 = f2
#             f2 = sum
#             if sum >= N:
#                 break
#         return l
# 

# Fixed program for the mutation:
# class Solution:
#     def nFibonacci(self, N):
#         f1 = 0
#         f2 = 1
#         print(f2)
#         l = [f1, f2]
#         for i in range(1, N):
#             sum = f1 + f2
#             l.append(sum)
#             f1 = f2
#             f2 = sum
#         if N in l:
#             l.append(N)
#         return l
# 

# Experiment performed on: 17/11/2023 - 11:58:28 GMT

# Expected output for 2_inp.txt:
# 0 1 1 2 3 5

# Actual output:
# 0 1 1 2 3 5 8
