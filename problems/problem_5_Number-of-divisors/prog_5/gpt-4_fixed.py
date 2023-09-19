class Solution:
    def count_divisors(self, N):
        ans = 0
        i = 1
        while i * i <= N:
            if N % i == 0:
                if i % 3 == 0:
                    ans += 1
                if i != N // i and N // i % 3 == 0:
                    ans += 1
            i += 1
        return ans


# Result cached on: 19/09/2023 - 14:57:02 GMT
