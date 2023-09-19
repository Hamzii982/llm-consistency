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
        ans = ("").join(ans)
        if p > m:
            ans = ans + S1[n:]
            return ans
        else:
            ans = ans + S2[n:]
            return ans


# Result cached on: 19/09/2023 - 18:36:05 GMT
