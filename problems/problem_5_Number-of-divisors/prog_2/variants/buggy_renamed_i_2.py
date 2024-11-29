class Solution:

    def count_divisors(self, n):
        c = 0
        l = []
        for renamed_i in range(1, n + 1):
            if n % renamed_i == 0 and renamed_i % 3 == 0:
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
# Renamed i to renamed_i
