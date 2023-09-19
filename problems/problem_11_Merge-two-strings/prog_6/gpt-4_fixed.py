class Solution:
    def merge(self, S1, S2):
        a = len(S1)
        b = len(S2)
        if a > b:
            v = ""
            w = a - b
            r = S1[:b]
            t = S2
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    v += j
            return v + S1[b:]
        elif a < b:
            v = ""
            w = b - a
            r = S2[:a]
            t = S1
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    v += j
            return v + S2[a:]
        else:
            v = ""
            r = S1[:b]
            t = S2
            d = [(i, j) for i, j in zip(r, t)]
            for i in d:
                for j in i:
                    v += j
            return v


# Result cached on: 19/09/2023 - 10:01:41 GMT
