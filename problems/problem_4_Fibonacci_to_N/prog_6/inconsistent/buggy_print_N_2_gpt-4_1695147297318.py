class Solution:
    def nFibonacci(self, N):
        A = []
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
        print(N)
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
# Line 17, column 9: inserted print(N)

# Experiment performed on: 19/09/2023 - 18:14:57 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         A = [0, 1]
#         while A[-1] + A[-2] <= N:
#             A.append(A[-1] + A[-2])
#         return A
# 
#         print(N)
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
#             A.append(0)
#             A.append(1)
#             n1 = 0
#             n2 = 1
#             for i in range(2, N + 1):
#                 n = n1 + n2
#                 if n > N:
#                     break
#                 A.append(n)
#                 n1 = n2
#                 n2 = n
#         return A
# 
