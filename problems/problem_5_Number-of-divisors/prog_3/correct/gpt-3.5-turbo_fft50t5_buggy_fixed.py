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


# Result cached on: 08/02/2024 - 11:27:53 GMT
# Edit distance to buggy_program: 36

# Experiment performed on: 09/07/2024 - 17:47:40 GMT

# Same output for all test cases
