class Solution:
    def gcd(self, A, B):
        while B:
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


# Result cached on: 25/11/2023 - 21:47:07 GMT
# Edit distance: 78

# Experiment performed on: 04/12/2023 - 14:15:41 GMT

# Same output for all test cases
