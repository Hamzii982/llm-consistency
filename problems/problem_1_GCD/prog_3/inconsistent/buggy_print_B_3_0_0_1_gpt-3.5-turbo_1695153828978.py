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
            for i in range(1, B):
                if A % i == 0 and B % i == 0:
                    l.append(i)
                    print(B)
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
# Line 16, column 21: inserted print(B)

# Experiment performed on: 19/09/2023 - 20:03:48 GMT

# Initial fixed program:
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
#                     print(B)
#             if len(l) <= 1:
#                 return l[0]
#             else:
#                 return l[-1]
# 
# 
# # Result cached on: 19/09/2023 - 18:45:37 GMT
# 

# Fixed program for the mutation:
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
