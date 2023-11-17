class Solution:
    def gcd(self, A, B):
        while A != 0 and B != 0:
            print(A)
            if A > B:
                A = A % B
            else:
                B = B % A
        return B


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Line 4, column 13: inserted print(A)

# Experiment performed on: 19/09/2023 - 18:04:00 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         while A != 0 and B != 0:
#             print(A)
#             if A > B:
#                 A = A % B
#             else:
#                 B = B % A
#         return A if B == 0 else B
# 

# Fixed program for the mutation:
# class Solution:
#     def gcd(self, A, B):
#         while B != 0:
#             A, B = B, A % B
#         return A
# 

# Experiment performed on: 17/11/2023 - 12:04:37 GMT

# Expected output for 11_inp.txt:
# 526

# Actual output:
# 0
