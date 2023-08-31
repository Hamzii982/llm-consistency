class Solution:
    def gcd(self, A, B):
        if A > B:
            A, B = (B, A)
        while B % A:
            print(A)
            A = B % A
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
# Line 6, column 13: inserted print(A)


# Initial fixed program:
# class Solution:
# 
#     def gcd(self, A, B):
#         if A == 0:
#             return B
#             print(A)
#         return self.gcd(B % A, A)

# Fixed program for the mutation:
# class Solution:
# 
#     def gcd(self, A, B):
#         if A > B:
#             A, B = (B, A)
#         while B % A:
#             A, B = (B % A, A)
#         return A
