class Solution:
    def count_divisors(self, N):
        count = 0
        a = int(N**0.5) + 1
        for i in range(1, a + 1):
            if N % i == 0:
                if i % 3 == 0:
                    count = count + 1
                if (N / i) % 3 == 0 and N / i != i:
                    count = count + 1
        return count


# Result cached on: 19/09/2023 - 10:58:15 GMT
