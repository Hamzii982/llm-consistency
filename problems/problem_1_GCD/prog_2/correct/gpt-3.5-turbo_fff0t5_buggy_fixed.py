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
# Edit distance to buggy_program: 76

# Experiment performed on: 09/07/2024 - 17:47:24 GMT

# Same output for all test cases
