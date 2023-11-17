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
            print(S2)
        ans = "".join(ans)
        if p > m:
            ans = ans + S1[-(p - n) :]
            return ans
        else:
            ans = ans + S2[-(m - n) :]
            return ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        S1, S2 = map(str, input().strip().split())
        ob = Solution()
        print(ob.merge(S1, S2))
# Driver Code Ends


# Mutations:
# Line 12, column 13: inserted print(S2)

# Experiment performed on: 22/09/2023 - 15:16:27 GMT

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
#             ans.append(a[i])
#             ans.append(b[i])
#             print(S2)
#         ans = "".join(ans)
#         if p > m:
#             ans = ans + S1[n:]
#             return ans
#         else:
#             ans = ans + S2[n:]
#             return ans
# 

# Fixed program for the mutation:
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
#             ans = ans + S1[-(p - n) :]
#             return ans
#         else:
#             ans = ans + S2[-(m - n) :]
#             return ans
# 

# Experiment performed on: 17/11/2023 - 11:56:09 GMT

# Expected output for 2_inp.txt:
# adbecf

# Actual output:
# adbecfdef
