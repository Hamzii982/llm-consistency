class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        print(N)
        cnt = 1
        for i in range(3, x + 1, 3):
            if N % i == 0:
                cnt += 2 if i != N // i else 1
        return cnt


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 07/11/2024 - 20:31:52 GMT

# Experiment performed on: 07/11/2024 - 20:31:52 GMT

# Same output for all test cases
