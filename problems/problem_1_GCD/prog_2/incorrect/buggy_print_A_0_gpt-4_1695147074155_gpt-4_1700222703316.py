class Solution:
    def gcd(self, A, B):
        print(A)
        a = min(A, B)
        for i in range(a + 1, 1, -1):
            if A % i == 0 and B % i == 0:
                return i


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Line 3, column 9: inserted print(A)

# Experiment performed on: 19/09/2023 - 18:11:14 GMT

# Fixed program:
# class Solution:
#     def gcd(self, A, B):
#         a = min(A, B)
#         for i in range(a, 0, -1):
#             if A % i == 0 and B % i == 0:
#                 return i
# 

# Set of fixes:
# Line 4: change "a + 1" into "a"

# Experiment performed on: 17/11/2023 - 12:05:03 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output: None 
# 

# Reason: timeout
