class Solution:
    def gcd(self, A, B):
        if A > B:
            A, B = (B, A)
        while B % A:
            A, B = (B % A, A)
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


# Result cached on: 08/07/2024 - 11:22:10 GMT

# Experiment performed on: 08/07/2024 - 15:18:07 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         if A > B:
#             A, B = (B, A)
#         while B % A:
#             A, B = (B % A, A)
#             if A > B:
#                 A, B = (B, A)
#         print(B)
#         return A
# 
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
