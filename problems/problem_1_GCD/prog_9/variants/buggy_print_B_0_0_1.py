class Solution:

    def gcd(self, A, B):
        while A != 0 and B != 0:
            if A > B:
                A = A % B
                print(B)
            else:
                B = B % A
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
# Line 6, column 17: inserted print(B)
