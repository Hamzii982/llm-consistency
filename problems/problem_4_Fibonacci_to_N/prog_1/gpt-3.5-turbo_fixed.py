class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        for i in range(1, N):
            sum = f1 + f2
            l.append(sum)
            f1 = f2
            f2 = sum
            if sum >= N:
                break
        return l


# Result cached on: 19/09/2023 - 18:47:55 GMT
