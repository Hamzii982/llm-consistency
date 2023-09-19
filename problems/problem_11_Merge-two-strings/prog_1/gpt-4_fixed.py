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


# Result cached on: 19/09/2023 - 10:04:59 GMT
