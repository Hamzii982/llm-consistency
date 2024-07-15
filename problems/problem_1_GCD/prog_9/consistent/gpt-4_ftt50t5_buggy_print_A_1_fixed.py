class Solution:
    def gcd(self, A, B):
        while A != 0 and B != 0:
            if A > B:
                A = A % B
            else:
                B = B % A
        return A if B == 0 else B


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 15/07/2024 - 12:13:20 GMT

# Experiment performed on: 15/07/2024 - 14:15:12 GMT

# Initial program:
# class Solution:
#     def gcd(self, A, B):
#         while A != 0 and B != 0:
#             if A > B:
#                 A = A % B
#             else:
#                 B = B % A
#         return A if B == 0 else B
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

# Reason: The model removed the inserted print statements
