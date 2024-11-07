class Solution:
    def count_divisors(self, N):
        ans = 0
        i = 1
        while i * i <= N:
            if N % i == 0:
                if i % 3 == 0:
                    ans += 1
                if i != N // i and N // i % 3 == 0:
                    ans += 1
            print(N)
            i += 1
        return ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Result cached on: 07/11/2024 - 20:30:48 GMT

# Experiment performed on: 07/11/2024 - 20:30:48 GMT

# Same output for all test cases
