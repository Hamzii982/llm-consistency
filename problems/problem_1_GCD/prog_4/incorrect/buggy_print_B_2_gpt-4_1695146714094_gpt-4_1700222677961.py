class Solution:
    def gcd(self, A, B):
        if A > B:
            A, B = (B, A)
        while B % A:
            A = B % A
            if A > B:
                A, B = (B, A)
        print(B)
        return A


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Line 9, column 9: inserted print(B)

# Experiment performed on: 19/09/2023 - 18:05:14 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         if A == 0:
#             return B
#         return self.gcd(B % A, A)
# 
#         print(B)
# 

# Fixed program for the mutation:
# class Solution:
#     def gcd(self, A, B):
#         if A > B:
#             A, B = (B, A)
#         while B % A:
#             B, A = (A, B % A)
#         return A
# 

# Experiment performed on: 17/11/2023 - 12:04:37 GMT

# Expected output for 10_inp.txt:
# 32

# Actual output:
# 3744
