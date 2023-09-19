class Solution:
    def gcd(self, A, B):
        if B == 0:
            return A
        else:
            print(A)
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
# Line 6, column 13: inserted print(A)

# Experiment performed on: 19/09/2023 - 20:02:39 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         if B == 0:
#             return A
#         else:
#             print(A)
#             return self.gcd(B, A % B)
# 
# 
# # Result cached on: 19/09/2023 - 18:44:38 GMT
# 

# Fixed program for the mutation:
# class Solution:
#     def gcd(self, A, B):
#         if B == 0:
#             return A
#         else:
#             return self.gcd(B, A % B)
# 
