class Solution:
    def gcd(self, A, B):
        while A != 0 and B != 0:
            if A > B:
                A = A % B
            else:
                B = B % A
        return A + B


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 08/02/2024 - 11:32:15 GMT
# Edit distance to buggy_program: 21

# Experiment performed on: 27/07/2024 - 08:13:55 GMT

# Initial program:
# class Solution:
#     def gcd(self, A, B):
#         while A != 0 and B != 0:
#             if A > B:
#                 A = A % B
#             else:
#                 B = B % A
#         return A + B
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
