class Solution:

    def count_divisors(self, N):
        if N % 3 != 0:
            return 0
        x = int(N**0.5)
        renamed_cnt = 1
        for i in range(3, x + 1, 3):
            if N % i == 0:
                renamed_cnt += 1
        return renamed_cnt


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Renamed cnt to renamed_cnt
