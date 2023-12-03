class Solution:
    def count_divisors(self, n):
        c = 0
        l = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                if i % 3 == 0:
                    c += 1
                if i != n // i and n // i % 3 == 0:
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


# Result cached on: 02/12/2023 - 08:17:39 GMT

# Experiment performed on: 02/12/2023 - 09:45:11 GMT

# Same output for all test cases
