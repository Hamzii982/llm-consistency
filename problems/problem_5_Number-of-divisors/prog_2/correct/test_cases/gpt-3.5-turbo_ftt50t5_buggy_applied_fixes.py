class Solution:
    def count_divisors(self, n):
        c = 0
        for i in range(1, n + 1):
            if n % i == 0 and i % 3 == 0:
                print(n)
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

# Result cached on: 07/11/2024 - 20:31:10 GMT

# Experiment performed on: 07/11/2024 - 20:31:10 GMT

# Same output for all test cases
