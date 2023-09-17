class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        c = 0
        for i in range(1, n):
            c = a + b
            a = b
            b = c
            if c <= n:
                k.append(c)
        return k


# Result cached on: 17/09/2023 - 22:20:30 GMT
