class Solution:
    def gcd(self, A, B):
        if B > A:
            A, B = (B, A)
        while B != 0:
            A, B = (B, A % B)
        return A


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 04/03/2024 - 11:26:42 GMT
# Edit distance: 50

# Experiment performed on: 08/04/2024 - 12:32:23 GMT

# Same output for all test cases
