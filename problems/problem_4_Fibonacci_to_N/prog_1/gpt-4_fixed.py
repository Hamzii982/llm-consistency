class Solution:
    def nFibonacci(self, N):
        f1 = 0
        f2 = 1
        l = [f1, f2]
        while True:
            sum = f1 + f2
            if sum > N:
                break
            l.append(sum)
            f1 = f2
            f2 = sum
        return l


# Result cached on: 19/09/2023 - 18:19:38 GMT
