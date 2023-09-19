class Solution:
    def gcd(self, A, B):
        print(A)
        if B == 0:
            return A
        else:
            return self.gcd(A, B % A)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Line 3, column 9: inserted print(A)

# Experiment performed on: 19/09/2023 - 18:44:43 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         print(A)
#         if B == 0:
#             return A
#         else:
#             return self.gcd(B, A % B)
# 

# Fixed program for the mutation:
# class Solution:
#     def gcd(self, A, B):
#         if A == 0:
#             return B
#         else:
#             return self.gcd(B % A, A)
# 
