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


# Result cached on: 02/12/2023 - 16:38:12 GMT

# Experiment performed on: 02/12/2023 - 18:25:09 GMT

# Same output for all test cases
