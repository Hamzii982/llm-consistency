class Solution:
    def nFibonacci(self, N):
        A = []
        if N == 0:
            A.append(0)
        else:
            print(N)
            if N == 1:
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
# Line 6, column 13: inserted print(N)

# Experiment performed on: 19/09/2023 - 18:19:00 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         A = [0, 1]
#         while A[-1] + A[-2] <= N:
#             A.append(A[-1] + A[-2])
#             print(N)
#         return A
# 

# Fixed program for the mutation:
# class Solution:
#     def nFibonacci(self, N):
#         A = [0, 1]
#         if N == 0:
#             return [0]
#         elif N == 1:
#             return A
#         else:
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

# Experiment performed on: 17/11/2023 - 12:05:13 GMT

# Expected output for 1_inp.txt:
# 0 1 1

# Actual output:
# 0 1
