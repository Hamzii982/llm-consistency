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


# Result cached on: 29/01/2024 - 21:06:01 GMT
# Edit distance: 21

# Experiment performed on: 08/04/2024 - 12:14:35 GMT

# Same output for all test cases
