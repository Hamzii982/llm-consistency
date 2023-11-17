class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        c = 0
        for i in range(1, n + 1):
            c = a + b
            a = b
            print(a)
            b = c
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
# Line 10, column 13: inserted print(a)

# Experiment performed on: 22/09/2023 - 21:17:02 GMT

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
#             print(a)
#             b = c
#             if c <= n:
#                 k.append(c)
#         return k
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

# Experiment performed on: 17/11/2023 - 11:58:37 GMT

# Expected output for 3_inp.txt:
# 0 1 1 2 3 5 8 13 21 34 55 89 144 233 377 610 987 1597 2584 4181 6765 10946 17711 28657 46368 75025 121393 196418 317811 514229 832040 1346269 2178309 3524578 5702887 9227465 14930352 24157817 39088169 63245986 102334155 165580141 267914296 433494437 701408733

# Actual output: None 
# 

# Reason: timeout
