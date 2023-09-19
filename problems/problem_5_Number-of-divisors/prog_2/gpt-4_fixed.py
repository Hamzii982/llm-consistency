class Solution:
    def count_divisors(self, n):
        c = 0
        l = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                if i % 3 == 0:
                    c += 1
                if (n // i != i) and (n // i) % 3 == 0:
                    c += 1
        return c


# Result cached on: 19/09/2023 - 11:18:28 GMT
