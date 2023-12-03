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


# Result cached on: 02/12/2023 - 11:50:38 GMT
# Edit distance: 69

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         if A == 0:
#             print(B)
#             return B
#         return self.gcd(B % A, A)
# 
# 
# 
