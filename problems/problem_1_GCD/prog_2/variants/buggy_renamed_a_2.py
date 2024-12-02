class Solution:

    def gcd(self, renamed_A, B):
        a = min(renamed_A, B)
        for i in range(a + 1, 1, -1):
            if renamed_A % i == 0 and B % i == 0:
                return i


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Renamed A to renamed_A
