class Solution:
    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        cnt = 0
        for i in range(3, x + 1):
            if N % i == 0 and i % 3 == 0:
                cnt += 1
                if i != N // i and N // i % 3 == 0:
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


# Result cached on: 29/01/2024 - 20:56:59 GMT
# Edit distance to buggy_program: 97

# Experiment performed on: 09/07/2024 - 14:05:04 GMT

# Expected output for 10_inp.txt:
# 12
# Actual output:
# 5
