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


# Result cached on: 02/12/2023 - 09:18:34 GMT
# Edit distance: 29

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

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
# 

# Reason: The model removed the inserted print statements
