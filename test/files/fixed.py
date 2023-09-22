class Solution:
    def nFibonacci(self, n):
        k = [0, 1]
        a = 0
        b = 1
        while b <= n:
            a, b = b, a + b
            if b <= n:
                k.append(b)
        return(n)
