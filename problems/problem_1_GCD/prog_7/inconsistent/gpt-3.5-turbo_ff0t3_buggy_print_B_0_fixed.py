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


# Result cached on: 25/11/2023 - 21:14:28 GMT
# Edit distance: 24

# Experiment performed on: 04/12/2023 - 15:33:01 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         print(B)
#         if B == 0:
#             return A
#         else:
#             return self.gcd(B, A % B)
# 
# 
# 
