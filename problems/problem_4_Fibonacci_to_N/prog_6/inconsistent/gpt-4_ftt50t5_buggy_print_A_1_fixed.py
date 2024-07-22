class Solution:
    def nFibonacci(self, N):
        A = [0, 1]
        if N == 0:
            A = [0]
        elif N == 1:
            A = [0, 1]
        else:
            n1 = 0
            n2 = 1
            while n1 + n2 <= N:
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


# Result cached on: 15/07/2024 - 14:03:45 GMT
# Edit distance to buggy_program: 74

# Experiment performed on: 22/07/2024 - 12:59:32 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, N):
#         A = [0, 1]
#         print(A)
#         while A[-1] + A[-2] <= N:
#             A.append(A[-1] + A[-2])
#         return A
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
