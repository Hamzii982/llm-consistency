class Solution:
    def nFibonacci(self, N):
        A = [0, 1]
        if N == 0:
            return [0]
        elif N == 1:
            return A
        else:
            n1 = 0
            n2 = 1
            while True:
                n = n1 + n2
                if n > N:
                    break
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


# Result cached on: 04/03/2024 - 11:32:00 GMT
# Edit distance to buggy_program: 112

# Experiment performed on: 27/07/2024 - 08:13:56 GMT

# Initial program:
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
#             while True:
#                 n = n1 + n2
#                 if n > N:
#                     break
#                 A.append(n)
#                 n1 = n2
#                 n2 = n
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

# Reason: The model removed the inserted print statements
