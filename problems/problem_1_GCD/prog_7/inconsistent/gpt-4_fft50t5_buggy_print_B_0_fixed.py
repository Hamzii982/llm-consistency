class Solution:
    def gcd(self, A, B):
        print(B)
        if B == 0:
            return A
        else:
            return self.gcd(B, A % B)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 04/03/2024 - 11:26:13 GMT
# Edit distance to buggy_program: 3

# Experiment performed on: 27/07/2024 - 08:13:56 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         print(B)
#         if A == 0:
#             return B
#         else:
#             return self.gcd(B % A, A)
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
