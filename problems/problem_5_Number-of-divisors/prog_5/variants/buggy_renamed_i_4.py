class Solution:

    def count_divisors(self, N):
        ans = 0
        renamed_i = 1
        while renamed_i * renamed_i <= N:
            if N % renamed_i == 0:
                if renamed_i % 3 == 0:
                    ans += 1
                elif renamed_i != N // renamed_i and N // renamed_i % 3 == 0:
                    ans += 1
            renamed_i += 1
        return ans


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
