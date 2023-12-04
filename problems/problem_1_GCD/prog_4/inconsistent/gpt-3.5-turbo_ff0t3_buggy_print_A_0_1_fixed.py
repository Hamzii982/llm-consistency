class Solution:
    def gcd(self, A, B):
        if A > B:
            A, B = (B, A)
        while B % A:
            A, B = (B % A, A)
        return A


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 25/11/2023 - 21:26:14 GMT
# Edit distance: 69

# Experiment performed on: 04/12/2023 - 15:33:01 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         if A == 0:
#             return B
#             print(A)
#         return self.gcd(B % A, A)
# 
# 
# 
