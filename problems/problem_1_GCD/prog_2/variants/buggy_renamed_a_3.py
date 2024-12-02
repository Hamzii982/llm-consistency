class Solution:

    def gcd(self, A, B):
        renamed_a = min(A, B)
        for i in range(renamed_a + 1, 1, -1):
            if A % i == 0 and B % i == 0:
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
# Renamed a to renamed_a
