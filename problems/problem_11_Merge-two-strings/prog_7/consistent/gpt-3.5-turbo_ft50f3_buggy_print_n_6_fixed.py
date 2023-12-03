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


# Result cached on: 01/12/2023 - 21:31:22 GMT
# Edit distance: 33

# Experiment performed on: 03/12/2023 - 10:11:30 GMT

# Initial program:
# class Solution:
#     def merge(self, S1, S2):
#         a = list(S1)
#         b = list(S2)
#         ans = []
#         p = len(a)
#         m = len(b)
#         n = min(p, m)
#         for i in range(0, n):
#             ans.append(a[i])
#             ans.append(b[i])
#         ans = "".join(ans)
#         if p > m:
#             ans = ans + S1[n:]
#             return ans
#         else:
#             ans = ans + S2[n:]
#             return ans
# 
# 
# 

# Reason: The model removed the inserted print statements
