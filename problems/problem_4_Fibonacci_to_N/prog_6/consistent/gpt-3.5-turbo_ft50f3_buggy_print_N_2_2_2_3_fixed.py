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
            A.append(n1)
            A.append(n2)
            for i in range(2, N + 1):
                n = n1 + n2
                A.append(n)
                n1 = n2
                n2 = n
        if N in A:
            return A
        else:
            return A[:-1]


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


# Result cached on: 02/12/2023 - 23:03:34 GMT
# Edit distance: 98

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial program:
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
#             A.append(n1)
#             A.append(n2)
#             for i in range(2, N + 1):
#                 n = n1 + n2
#                 A.append(n)
#                 n1 = n2
#                 n2 = n
#         if N in A:
#             return A
#         else:
#             return A[:-1]
# 
# 
# 

# Reason: The model removed the inserted print statements
