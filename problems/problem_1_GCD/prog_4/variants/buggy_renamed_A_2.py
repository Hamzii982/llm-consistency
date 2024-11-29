class Solution:

    def gcd(self, renamed_A, B):
        if A > B:
            A, B = (B, A)
        while B % A:
            renamed_A = B % renamed_A
            if renamed_A > B:
                renamed_A, B = (B, renamed_A)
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
# Renamed A to renamed_A
