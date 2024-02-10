class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        c = 0
        for i in range(1, n + 1):
            c = a + b
            a = b
            b = c
            if c <= n:
                k.append(c)
            else:
                break
        return k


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


# Result cached on: 29/01/2024 - 21:07:37 GMT
# Edit distance: 39

# Experiment performed on: 09/02/2024 - 22:26:19 GMT

# Initial program:
# class Solution:
#     def nFibonacci(self, n):
#         k = [0, 1]
#         a = 0
#         b = 1
#         c = 0
#         for i in range(1, n + 1):
#             c = a + b
#             a = b
#             b = c
#             if c <= n:
#                 k.append(c)
#             else:
#                 break
#         return k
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
