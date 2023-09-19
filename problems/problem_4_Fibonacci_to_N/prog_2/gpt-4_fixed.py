class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        while b <= n:
            a, b = b, a + b
            if b <= n:
                k.append(b)
        return k


# Result cached on: 19/09/2023 - 18:22:58 GMT
