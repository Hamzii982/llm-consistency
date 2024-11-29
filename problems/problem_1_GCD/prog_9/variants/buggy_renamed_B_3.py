class Solution:

    def gcd(self, A, renamed_B):
        while A != 0 and B != 0:
            if A > B:
                A = A % B
            else:
                renamed_B = renamed_B % A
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
# Renamed B to renamed_B
