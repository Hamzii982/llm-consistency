class Solution:
    def gcd(self, A, B):
        if A > B:
            A, B = (B, A)
        while B % A != 0:
            B, A = (A, B % A)
        return A


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 04/03/2024 - 11:26:54 GMT
# Edit distance to buggy_program: 64

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         if B > A:
#             A, B = (B, A)
#         while B != 0:
#             A, B = (B, A % B)
#         return A
# 
#         print(B)
# 
# # Driver Code Starts
# if __name__ == "__main__":
#     t = int(input())
#     for _ in range(t):
#         A, B = list(map(int, input().strip().split()))
#         ob = Solution()
#         print(ob.gcd(A, B))
# # Driver Code Ends
# 
