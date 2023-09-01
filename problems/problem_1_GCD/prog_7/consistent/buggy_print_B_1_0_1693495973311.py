class Solution:
    def gcd(self, A, B):
        if B == 0:
            return A
        else:
            print(B)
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
# Line 6, column 13: inserted print(B)


# Initial fixed program:
# class Solution:
# 
#     def gcd(self, A, B):
#         if B == 0:
#             return A
#             print(B)
#         else:
#             return self.gcd(B, A % B)

# Fixed program for the mutation:
# class Solution:
# 
#     def gcd(self, A, B):
#         if B == 0:
#             return A
#         else:
#             return self.gcd(B, A % B)

# Reason: The model removed the inserted print statements
