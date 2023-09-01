class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        for i in range(1, N + 1):
            sum = f1 + f2
            l.append(sum)
            f1 = f2
            f2 = sum
            print(N)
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
# Line 11, column 13: inserted print(N)


# Initial fixed program:
# class Solution:
# 
#     def nFibonacci(self, N):
#         f1 = 0
#         f2 = 1
#         l = [f1, f2]
#         for i in range(2, N + 1):
#             sum = f1 + f2
#             l.append(sum)
#             f1 = f2
#             print(N)
#             f2 = sum
#         return l

# Fixed program for the mutation:
# class Solution:
# 
#     def nFibonacci(self, N):
#         f1 = 0
#         f2 = 1
#         l = [f1, f2]
#         for i in range(1, N):
#             sum = f1 + f2
#             l.append(sum)
#             f1 = f2
#             f2 = sum
#         if N in l:
#             l.append(N)
#         return l
