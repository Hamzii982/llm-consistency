class Solution:
    def gcd(self, A, B):
        l = []
        if A >= B:
            for i in range(1, A):
                if A % i == 0 and B % i == 0:
                    l.append(i)
            if len(l) <= 1:
                return l[0]
            else:
                return l[-1]
        else:
            print(B)
            for i in range(1, B):
                if A % i == 0 and B % i == 0:
                    l.append(i)
            if len(l) <= 1:
                return l[0]
            else:
                return l[-1]


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Line 13, column 13: inserted print(B)

# Experiment performed on: 22/09/2023 - 17:26:26 GMT

# Fixed program:
# class Solution:
#     def gcd(self, A, B):
#         l = []
#         if A >= B:
#             for i in range(1, B + 1):
#                 if A % i == 0 and B % i == 0:
#                     l.append(i)
#             if len(l) <= 1:
#                 return l[0]
#             else:
#                 return l[-1]
#         else:
#             for i in range(1, A + 1):
#                 if A % i == 0 and B % i == 0:
#                     l.append(i)
#             if len(l) <= 1:
#                 return l[0]
#             else:
#                 return l[-1]
# 

# Set of fixes:
# Line 5: change "range(1, A)" into "range(1, B + 1)"
# Line 13: change "range(1, B)" into "range(1, A + 1)"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:04:40 GMT

# Expected output for 10_inp.txt:
# 32

# Actual output: None 
# 

# Reason: timeout
