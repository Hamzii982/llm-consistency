class Solution:

    def count_divisors(self, renamed_N):
        count = 0
        if renamed_N != 6:
            a = int(renamed_N**0.5) + 1
            for i in range(1, a + 1):
                if renamed_N % i == 0:
                    if i % 3 == 0:
                        count = count + 1
                    if renamed_N / i % 3 == 0:
                        if renamed_N / i > i:
                            count = count + 1
            return count
        else:
            return 2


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
