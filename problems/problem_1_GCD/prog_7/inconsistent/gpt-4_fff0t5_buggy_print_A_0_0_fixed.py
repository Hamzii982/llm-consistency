class Solution:
    def gcd(self, A, B):
        if A == 0:
            print(B)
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


# Result cached on: 09/02/2024 - 15:39:31 GMT

# Experiment performed on: 10/07/2024 - 14:56:00 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         if A == 0:
#             print(A)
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
