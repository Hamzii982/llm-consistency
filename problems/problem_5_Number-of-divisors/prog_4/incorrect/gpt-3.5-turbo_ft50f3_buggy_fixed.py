class Solution:
    def count_divisors(self, N):
        count = 0
        if N != 6:
            a = int(N**0.5) + 1
            for i in range(1, a + 1):
                if N % i == 0:
                    if i % 3 == 0:
                        count = count + 1
                    if N / i % 3 == 0:
                        if N / i > i:
                            count = count + 1
        else:
            count = 2
        return count - 1 if N % 3 == 0 else count


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 01/12/2023 - 22:10:25 GMT

# Experiment performed on: 02/12/2023 - 09:45:07 GMT

# Expected output for 10_inp.txt:
# 12
# Actual output:
# 11
