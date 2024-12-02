class Solution:

    def count_divisors(self, n):
        renamed_c = 0
        l = []
        for i in range(1, n + 1):
            if n % i == 0 and i % 3 == 0:
                renamed_c += 1
        return renamed_c


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        N = int(input())
        ob = Solution()
        print(ob.count_divisors(N))
# Driver Code Ends


# Mutations:
# Renamed c to renamed_c
