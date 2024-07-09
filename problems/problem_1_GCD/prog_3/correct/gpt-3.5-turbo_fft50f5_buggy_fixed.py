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


# Result cached on: 08/02/2024 - 11:32:32 GMT
# Edit distance to buggy_program: 418

# Experiment performed on: 09/07/2024 - 14:06:31 GMT

# Same output for all test cases
