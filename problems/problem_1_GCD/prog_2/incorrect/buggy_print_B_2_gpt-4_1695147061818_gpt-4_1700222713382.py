class Solution:
    def gcd(self, A, B):
        a = min(A, B)
        for i in range(a + 1, 1, -1):
            if A % i == 0 and B % i == 0:
                return i
        print(B)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Line 7, column 9: inserted print(B)

# Experiment performed on: 19/09/2023 - 18:11:01 GMT

# Initial fixed program:
# class Solution:
#     def gcd(self, A, B):
#         a = min(A, B)
#         for i in range(a, 0, -1):
#             if A % i == 0 and B % i == 0:
#                 return i
#         print(B)
# 

# Fixed program for the mutation:
# class Solution:
#     def gcd(self, A, B):
#         a = min(A, B)
#         for i in range(a, 0, -1):
#             if A % i == 0 and B % i == 0:
#                 return i
#         return 1
# 

# Experiment performed on: 17/11/2023 - 12:05:13 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output: None 
# 

# Reason: timeout
