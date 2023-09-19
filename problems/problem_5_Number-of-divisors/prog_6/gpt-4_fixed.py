class Solution:
    def count_divisors(self, N):
        x = int(N**0.5)
        cnt = 0
        for i in range(1, x + 1):
            if N % i == 0:
                if i % 3 == 0:
                    cnt += 1
                if N // i != i and N // i % 3 == 0:
                    cnt += 1
        return cnt


# Result cached on: 19/09/2023 - 10:53:46 GMT
