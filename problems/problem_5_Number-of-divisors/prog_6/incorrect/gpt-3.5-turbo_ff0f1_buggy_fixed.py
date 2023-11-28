class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        cnt = 1
        for i in range(3, x + 1):
            if N % i == 0 and i % 3 == 0:
                cnt += 1
        return cnt


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 25/11/2023 - 10:10:40 GMT
# Edit distance: 20

# Experiment performed on: 27/11/2023 - 11:20:47 GMT

# Expected output for 10_inp.txt:
# 12

# Actual output:
# 6
