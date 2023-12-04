class Solution:
    def gcd(self, A, B):
        a = min(A, B)
        for i in range(a, 0, -1):
            if A % i == 0 and B % i == 0:
                return i
        print(a)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 25/11/2023 - 21:55:08 GMT
# Edit distance: 5

# Experiment performed on: 04/12/2023 - 21:01:12 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         while B:
#             A, B = (B, A % B)
#         return A
# 
#         print(a)
# 
# 
