class Solution:

    def gcd(self, A, B):
        if A > B:
            A, B = (B, A)
        while B % A:
            A = B % A
            if A > B:
                print(B)
                A, B = (B, A)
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
# Line 8, column 17: inserted print(B)
