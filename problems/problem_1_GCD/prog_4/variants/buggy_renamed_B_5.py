class Solution:

    def gcd(self, A, renamed_B):
        if A > B:
            A, B = (B, A)
        while B % A:
            A = B % A
            if A > B:
                A, renamed_B = (renamed_B, A)
        return A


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
