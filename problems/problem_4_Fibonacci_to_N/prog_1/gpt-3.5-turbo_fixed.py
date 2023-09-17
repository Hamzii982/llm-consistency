class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        for i in range(2, N + 1):
            sum = f1 + f2
            l.append(sum)
            f1 = f2
            f2 = sum
        return l


# Result cached on: 17/09/2023 - 22:19:47 GMT
