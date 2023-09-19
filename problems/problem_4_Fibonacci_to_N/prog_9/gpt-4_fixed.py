class Solution:
    def nFibonacci(self, N):
        ans = []
        if N == 0:
            return ans
        ans.append(0)
        if N == 1:
            ans.append(1)
            return ans
        ans.append(1)
        a = 1
        b = 1
        c = a + b
        while c <= N:
            ans.append(c)
            a, b = b, c
            c = a + b
        return ans


# Result cached on: 19/09/2023 - 18:11:48 GMT
