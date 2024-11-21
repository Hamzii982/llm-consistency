from math import sqrt


class Solution:

    def count_divisors(self, N):
        s = int(sqrt(N))
        c = 0
        for renamed_i in range(1, s + 1):
            if N % renamed_i == 0 and renamed_i % 3 == 0:
                c += 1
            if renamed_i != N // renamed_i and N // renamed_i % 3 == 0:
                c += 1
        return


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
