class Solution:
    def gcd(self, A, B):
        l = []
        if A >= B:
            for i in range(1, B + 1):
                if A % i == 0 and B % i == 0:
                    l.append(i)
            if len(l) <= 1:
                return l[0]
            else:
                return l[-1]
        else:
            for i in range(1, A + 1):
                if A % i == 0 and B % i == 0:
                    l.append(i)
            if len(l) <= 1:
                return l[0]
            else:
                return l[-1]


# Result cached on: 17/09/2023 - 22:18:06 GMT
