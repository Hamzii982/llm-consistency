class Solution:

    def gcd(self, A, renamed_B):
        if A > renamed_B:
            A, renamed_B = (renamed_B, A)
        while renamed_B % A:
            A = renamed_B % A
            if A > renamed_B:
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
