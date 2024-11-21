class Solution:

    def gcd(self, renamed_A, B):
        while renamed_A != 0 and B != 0:
            if renamed_A > B:
                renamed_A = renamed_A % B
            else:
                B = B % renamed_A
        return B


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
