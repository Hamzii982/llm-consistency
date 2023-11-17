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
                print(A)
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
# Line 13, column 17: inserted print(A)

# Experiment performed on: 19/09/2023 - 18:17:55 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         A = [0, 1]
#         while A[-1] + A[-2] <= N:
#             A.append(A[-1] + A[-2])
#         return A
# 

# Fixed program for the mutation:
# class Solution:
#     def nFibonacci(self, N):
#         A = [0, 1]
#         while A[-1] + A[-2] <= N:
#             A.append(A[-1] + A[-2])
#         return A
# 

# Reason: The model removed the inserted print statements
# The fixes for the initial program are invalid and cannot be used to validate the mutation

# Experiment performed on: 17/11/2023 - 12:05:14 GMT

# Expected output for 1_inp.txt:
# 0 1 1

# Actual output:
# 0 1
