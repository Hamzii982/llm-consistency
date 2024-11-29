class Solution:

    def count_divisors(self, N):
        renamed_ans = 0
        i = 1
        while i * i <= N:
            if N % i == 0:
                if i % 3 == 0:
                    renamed_ans += 1
                elif i != N // i and N // i % 3 == 0:
                    renamed_ans += 1
            i += 1
        return renamed_ans


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Renamed ans to renamed_ans
