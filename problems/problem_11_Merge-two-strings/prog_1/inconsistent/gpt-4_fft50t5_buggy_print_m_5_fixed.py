class Solution:
    def merge(self, S1, S2):
        a = S1
        b = S2
        c = ""
        n = len(a)
        m = len(b)
        print(m)
        i = 0
        j = 0
        while i < n or j < m:
            if i < n:
                c += a[i]
                i += 1
            if j < m:
                c += b[j]
                j += 1
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Result cached on: 04/03/2024 - 11:13:16 GMT
# Edit distance to buggy_program: 43

# Experiment performed on: 27/07/2024 - 08:13:56 GMT

# Initial fixed program:
# class Solution:
#     def merge(self, S1, S2):
#         a = S1
#         b = S2
#         c = ""
#         n = len(a)
#         m = len(b)
#         print(m)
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
# # Driver Code Starts
# if __name__ == "__main__":
#     t = int(input())
#     for _ in range(t):
#         S1, S2 = map(str, input().strip().split())
#         ob = Solution()
#         print(ob.merge(S1, S2))
# # Driver Code Ends
# 
