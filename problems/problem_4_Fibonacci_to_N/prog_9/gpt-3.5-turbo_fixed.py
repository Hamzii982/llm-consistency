class Solution:
    def nFibonacci(self, N):
        ans = []
        if N == 0:
            ans.append(0)
        elif N == 1:
            ans.append(0)
            ans.append(1)
        else:
            ans.append(0)
            ans.append(1)
            a = 0
            b = 1
            c = a + b
            while c <= N:
                ans.append(c)
                a, b = b, c
                c = a + b
        return ans


# Result cached on: 19/09/2023 - 18:46:49 GMT
