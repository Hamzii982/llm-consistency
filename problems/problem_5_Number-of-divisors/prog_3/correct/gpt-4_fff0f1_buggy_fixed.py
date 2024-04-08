from math import sqrt


class Solution:
    def count_divisors(self, N):
        s = int(sqrt(N))
        c = 0
        for i in range(1, s + 1):
            if N % i == 0:
                if i % 3 == 0:
                    c += 1
                if i != N // i and N // i % 3 == 0:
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


# Result cached on: 09/02/2024 - 15:24:27 GMT
# Edit distance: 53

# Experiment performed on: 08/04/2024 - 12:16:23 GMT

# Same output for all test cases
