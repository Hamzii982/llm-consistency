class Solution:
    def merge(self, S1, S2):
        a = S1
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
        print(d)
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
# Line 16, column 9: inserted print(d)

# Experiment performed on: 19/09/2023 - 19:58:15 GMT

# Initial fixed program:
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
#         print(d)
#         return c
# 
# 
# # Result cached on: 19/09/2023 - 18:38:17 GMT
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
