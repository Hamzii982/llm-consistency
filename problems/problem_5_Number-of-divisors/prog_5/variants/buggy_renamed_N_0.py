class Solution:

    def count_divisors(self, renamed_N):
        ans = 0
        i = 1
        while i * i <= renamed_N:
            if renamed_N % i == 0:
                if i % 3 == 0:
                    ans += 1
                elif i != renamed_N // i and renamed_N // i % 3 == 0:
                    ans += 1
            i += 1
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
# Renamed N to renamed_N
