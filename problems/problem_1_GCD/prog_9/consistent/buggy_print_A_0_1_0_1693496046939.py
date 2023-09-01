class Solution:
    def gcd(self, A, B):
        while A != 0 and B != 0:
            if A > B:
                A = A % B
            else:
                print(A)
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
# Line 7, column 17: inserted print(A)


# Initial fixed program:
# class Solution:
# 
#     def gcd(self, A, B):
#         while A != 0 and B != 0:
#             if A > B:
#                 A = A % B
#                 print(A)
#             else:
#                 B = B % A
#         return A + B

# Fixed program for the mutation:
# class Solution:
# 
#     def gcd(self, A, B):
#         while A != 0 and B != 0:
#             if A > B:
#                 A = A % B
#             else:
#                 B = B % A
#         return A + B

# Reason: The model removed the inserted print statements
