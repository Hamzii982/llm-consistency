class Solution:
    def count_divisors(self, n):
        c = 0
        l = []
        for i in range(1, int(n**0.5) + 1):
            if n % i == 0:
                if i % 3 == 0:
                    c += 1
                if n // i != i and n // i % 3 == 0:
                    c += 1
            print(n)
        return c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 07/11/2024 - 20:31:53 GMT

# Experiment performed on: 07/11/2024 - 20:31:53 GMT

# Same output for all test cases
