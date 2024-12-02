from math import sqrt


class Solution:

    def count_divisors(self, renamed_N):
        s = int(sqrt(renamed_N))
        c = 0
        for i in range(1, s + 1):
            if renamed_N % i == 0 and i % 3 == 0:
                c += 1
            if i != renamed_N // i and renamed_N // i % 3 == 0:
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
# Renamed N to renamed_N
