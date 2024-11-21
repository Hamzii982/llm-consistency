class Solution:

    def count_divisors(self, renamed_n):
        c = 0
        l = []
        for i in range(1, renamed_n + 1):
            if renamed_n % i == 0 and i % 3 == 0:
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


# Mutations:
# Renamed n to renamed_n
