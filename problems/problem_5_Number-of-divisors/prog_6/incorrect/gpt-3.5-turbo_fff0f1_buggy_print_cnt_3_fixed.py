class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        cnt = 0
        for i in range(3, x + 1, 3):
            if N % i == 0:
                cnt += 1
        return cnt + 1


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 29/01/2024 - 20:57:14 GMT
# Edit distance to buggy_program: 24

# Experiment performed on: 09/07/2024 - 17:43:00 GMT

# Expected output for 10_inp.txt:
# 12
# Actual output:
# 6
