class Solution:

    def gcd(self, A, renamed_B):
        a = min(A, renamed_B)
        for i in range(a + 1, 1, -1):
            if A % i == 0 and renamed_B % i == 0:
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
# Renamed B to renamed_B
