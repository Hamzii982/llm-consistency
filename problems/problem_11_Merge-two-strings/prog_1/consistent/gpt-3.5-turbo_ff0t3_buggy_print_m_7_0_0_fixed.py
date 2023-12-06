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
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Result cached on: 24/11/2023 - 22:21:11 GMT
# Edit distance: 33

# Experiment performed on: 05/12/2023 - 13:50:14 GMT

# Initial program:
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
# 
# 

# Reason: The model removed the inserted print statements
