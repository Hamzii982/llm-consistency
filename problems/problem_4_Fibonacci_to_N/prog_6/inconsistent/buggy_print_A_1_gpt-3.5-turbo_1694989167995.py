class Solution:
    def nFibonacci(self, N):
        A = []
        print(A)
        if N == 0:
            A.append(0)
        elif N == 1:
            A.append(0)
            A.append(1)
        else:
            n1 = 0
            n2 = 1
            for i in range(2, N + 1):
                n = n1 + n2
                A.append(n)
                n1 = n2
                n2 = n
        return A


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
# Line 4, column 9: inserted print(A)

# Experiment performed on: 17/09/2023 - 22:19:27 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         A = []
#         print(A)
#         if N == 0:
#             A.append(0)
#         elif N == 1:
#             A.append(0)
#             A.append(1)
#         else:
#             n1 = 0
#             n2 = 1
#             A.append(n1)
#             A.append(n2)
#             for i in range(2, N + 1):
#                 n = n1 + n2
#                 A.append(n)
#                 n1 = n2
#                 n2 = n
#         return A
# 

# Fixed program for the mutation:
# class Solution:
#     def nFibonacci(self, N):
#         A = []
#         if N == 0:
#             A.append(0)
#         elif N == 1:
#             A.append(0)
#             A.append(1)
#         else:
#             n1 = 0
#             n2 = 1
#             for i in range(2, N + 1):
#                 n = n1 + n2
#                 A.append(n)
#                 n1 = n2
#                 n2 = n
#         return A
# 
# 
# if __name__ == "__main__":
#     t = int(input())
#     for _ in range(t):
#         N = int(input())
#         ob = Solution()
#         ans = ob.nFibonacci(N)
#         for i in ans:
#             print(i, end=" ")
#         print()
# 
