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
            print(c)
            if c <= n:
                k.append(c)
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


# Mutations:
# Line 11, column 13: inserted print(c)

# Experiment performed on: 19/09/2023 - 20:07:05 GMT

# Initial fixed program:
# class Solution:
#     def nFibonacci(self, n):
#         k = [0, 1]
#         a = 0
#         b = 1
#         c = 0
#         for i in range(1, n):
#             c = a + b
#             a = b
#             b = c
#             print(c)
#             if c <= n:
#                 k.append(c)
#         return k
# 
# 
# # Result cached on: 19/09/2023 - 18:48:48 GMT
# 

# Fixed program for the mutation:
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
#         return k
# 
