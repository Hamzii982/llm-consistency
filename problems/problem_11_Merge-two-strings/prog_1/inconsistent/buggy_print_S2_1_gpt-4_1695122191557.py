class Solution:
    def merge(self, S1, S2):
        a = S1
        print(S2)
        b = S2
        c = ""
        n = len(a)
        m = len(b)
        i = 0
        d = n + m
        while len(c) < d:
            if i < n:
                c += a[i]
                if i < m:
                    c += b[i]
            i += 1
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(S2)

# Experiment performed on: 19/09/2023 - 11:16:31 GMT

# Initial fixed program:
# class Solution:
#     def merge(self, S1, S2):
#         a = S1
#         print(S2)
#         b = S2
#         c = ""
#         n = len(a)
#         m = len(b)
#         i = 0
#         d = n + m
#         while len(c) < d:
#             if i < n:
#                 c += a[i]
#             if i < m:
#                 c += b[i]
#             i += 1
#         return c
# 
# 
# # Result cached on: 19/09/2023 - 10:04:59 GMT
# 

# Fixed program for the mutation:
# class Solution:
#     def merge(self, S1, S2):
#         a = S1
#         b = S2
#         c = ""
#         n = len(a)
#         m = len(b)
#         i = 0
#         d = n + m
#         while len(c) < d:
#             if i < n:
#                 c += a[i]
#             if i < m:
#                 c += b[i]
#             i += 1
#         return c
# 
