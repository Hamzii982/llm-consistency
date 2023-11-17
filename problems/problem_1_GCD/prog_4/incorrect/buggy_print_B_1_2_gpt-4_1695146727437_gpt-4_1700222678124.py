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
# Line 9, column 13: inserted print(B)

# Experiment performed on: 19/09/2023 - 18:05:27 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)

# Fixed program for the mutation:
# class Solution:
#     def gcd(self, A, B):
#         if A > B:
#             A, B = (B, A)
#         while B % A:
#             temp = B
#             B = A
#             A = temp % A
#             print(B)
#         return A
# 

# Experiment performed on: 17/11/2023 - 12:04:38 GMT

# Expected output for 10_inp.txt:
# 32

# Actual output:
# 3744
