class Solution:
    def gcd(self, A, B):
        if B == 0:
            return A
        return self.gcd(B, A % B)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 08/07/2024 - 11:22:37 GMT
# Edit distance to buggy_program: 411

# Experiment performed on: 09/07/2024 - 14:08:41 GMT

# Same output for all test cases
