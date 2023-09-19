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

# Experiment performed on: 19/09/2023 - 20:03:05 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         while A != 0 and B != 0:
#             print(A)
#             if A > B:
#                 A = A % B
#             else:
#                 B = B % A
#         return A + B
# 
# 
# # Result cached on: 19/09/2023 - 18:44:58 GMT
# 

# Fixed program for the mutation:
# class Solution:
#     def gcd(self, A, B):
#         while A != 0 and B != 0:
#             if A > B:
#                 A = A % B
#             else:
#                 B = B % A
#         return A + B
# 
