class Solution:
    def gcd(self, A, B):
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


# Result cached on: 04/03/2024 - 11:26:19 GMT

# Experiment performed on: 12/03/2024 - 18:59:14 GMT

# Same output for all test cases
