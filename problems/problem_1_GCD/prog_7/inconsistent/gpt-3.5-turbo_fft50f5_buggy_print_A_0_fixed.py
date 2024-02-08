class Solution:
    def gcd(self, A, B):
        if A == 0:
            return B
        else:
            return self.gcd(B % A, A)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 08/02/2024 - 11:32:05 GMT

# Experiment performed on: 08/02/2024 - 11:46:09 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         print(A)
#         if B == 0:
#             return A
#         else:
#             return self.gcd(B, A % B)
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
