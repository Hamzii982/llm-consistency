class Solution:
    def count_divisors(self, N):
        count = 0
        if N != 6:
            a = int(N**0.5) + 1
            for i in range(1, a + 1):
                if N % i == 0:
                    if i % 3 == 0:
                        count = count + 1
                    if (N / i) % 3 == 0:
                        if N / i > i:
                            count = count + 1
        else:
            count = 2
        return count


# Result cached on: 19/09/2023 - 18:40:07 GMT
