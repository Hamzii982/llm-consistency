class Solution:
    def gcd(self, A, B):
        a = min(A, B)
        for i in range(a + 1, 1, -1):
            if A % i == 0 and B % i == 0:
                return i
            print(i)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Line 7, column 13: inserted print(i)

# Experiment performed on: 19/09/2023 - 18:11:25 GMT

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

# Experiment performed on: 17/11/2023 - 12:05:05 GMT

# Expected output for 10_inp.txt:
# 32

# Actual output: None 
# 

# Reason: timeout
