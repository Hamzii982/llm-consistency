class Solution:
    def merge(self, S1, S2):
        a = list(S1)
        b = list(S2)
        ans = []
        p = len(a)
        m = len(b)
        n = min(p, m)
        for i in range(0, n):
            ans.append(a[i])
            ans.append(b[i])
        ans = "".join(ans)
        if p > m:
            ans = ans + S1[n:]
            return ans
        else:
            ans = ans + S2[n:]
            return ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Result cached on: 29/01/2024 - 20:54:56 GMT
# Edit distance to buggy_program: 37

# Experiment performed on: 27/07/2024 - 08:13:54 GMT

# Initial fixed program:
# class Solution:
#     def merge(self, S1, S2):
#         a = list(S1)
#         b = list(S2)
#         ans = []
#         p = len(a)
#         m = len(b)
#         n = min(p, m)
#         for i in range(0, n):
#             print(m)
#             ans.append(a[i])
#             ans.append(b[i])
#         ans = "".join(ans)
#         if p > m:
#             ans = ans + S1[-(p - n) :]
#             return ans
#         else:
#             ans = ans + S2[-(m - n) :]
#             return ans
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
