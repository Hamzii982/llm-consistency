class Solution:
    def gcd(self, A, B):
        a = min(A, B)
        for i in range(a + 1, 1, -1):
            print(i)
            if A % i == 0 and B % i == 0:
                return i


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Line 5, column 13: inserted print(i)

# Experiment performed on: 17/09/2023 - 22:18:47 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         while B:
#             A, B = B, A % B
#             print(i)
#         return A
# 

# Fixed program for the mutation:
# class Solution:
#     def gcd(self, A, B):
#         a = min(A, B)
#         for i in range(a, 0, -1):
#             if A % i == 0 and B % i == 0:
#                 return i
# 
