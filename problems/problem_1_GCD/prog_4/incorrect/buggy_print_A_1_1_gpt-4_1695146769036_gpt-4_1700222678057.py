class Solution:
    def gcd(self, A, B):
        if A > B:
            A, B = (B, A)
        while B % A:
            A = B % A
            print(A)
            if A > B:
                A, B = (B, A)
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
# Line 7, column 13: inserted print(A)

# Experiment performed on: 19/09/2023 - 18:06:09 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)

# Fixed program for the mutation:
# class Solution:
#     def gcd(self, A, B):
#         if A > B:
#             A, B = (B, A)
#         while B % A:
#             A, B = (B % A, A)
#         return A
# 

# Experiment performed on: 17/11/2023 - 12:04:38 GMT

# Expected output for 10_inp.txt:
# 32

# Actual output:
# 3744
