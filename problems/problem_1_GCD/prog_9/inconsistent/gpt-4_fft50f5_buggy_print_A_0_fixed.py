class Solution:
    def gcd(self, A, B):
        print(A)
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


# Result cached on: 04/03/2024 - 11:26:33 GMT
# Edit distance to buggy_program: 17

# Experiment performed on: 27/07/2024 - 08:13:56 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         print(A)
#         while B != 0:
#             A, B = (B, A % B)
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
