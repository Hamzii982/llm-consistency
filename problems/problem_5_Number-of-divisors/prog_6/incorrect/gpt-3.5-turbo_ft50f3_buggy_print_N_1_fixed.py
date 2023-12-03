class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        cnt = 1
        for i in range(3, x + 1):
            if N % i == 0 and i % 3 == 0:
                cnt += 1
        return cnt + (N % 3 == 0)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 02/12/2023 - 15:40:32 GMT

# Experiment performed on: 02/12/2023 - 18:25:00 GMT

# Expected output for 10_inp.txt:
# 12
# Actual output:
# 7
