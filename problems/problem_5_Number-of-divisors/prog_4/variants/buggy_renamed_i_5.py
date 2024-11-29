class Solution:

    def count_divisors(self, N):
        count = 0
        if N != 6:
            a = int(N**0.5) + 1
            for renamed_i in range(1, a + 1):
                if N % renamed_i == 0:
                    if renamed_i % 3 == 0:
                        count = count + 1
                    if N / renamed_i % 3 == 0:
                        if N / renamed_i > renamed_i:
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
# Renamed i to renamed_i
