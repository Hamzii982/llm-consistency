class Solution:
    def gcd(self, A, B):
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


# Result cached on: 25/11/2023 - 21:14:16 GMT
# Edit distance: 24

# Experiment performed on: 27/11/2023 - 19:15:56 GMT

# Initial program:
# class Solution:
#     def gcd(self, A, B):
#         if B == 0:
#             return A
#         else:
#             return self.gcd(B, A % B)
# 
# 
# 

# Reason: The model removed the inserted print statements
