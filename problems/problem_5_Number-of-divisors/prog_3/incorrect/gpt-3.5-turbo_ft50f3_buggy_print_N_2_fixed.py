from math import sqrt


class Solution:
    def count_divisors(self, N):
        s = int(sqrt(N))
        c = 0
        for i in range(1, s + 1):
            if N % i == 0 and i % 3 == 0:
                c += 1
            if i != N // i and N // i % 3 == 0:
                c += 1
        if s * s == N and s % 3 == 0:
            c += 1
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 02/12/2023 - 08:15:55 GMT

# Experiment performed on: 02/12/2023 - 09:45:09 GMT

# Expected output for 11_inp.txt:
# 12
# Actual output:
# 79
