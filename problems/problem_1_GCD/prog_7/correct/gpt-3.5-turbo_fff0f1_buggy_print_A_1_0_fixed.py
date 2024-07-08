class Solution:
    def gcd(self, A, B):
        if B == 0:
            return A
        else:
            return self.gcd(B, A % B)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 29/01/2024 - 21:04:54 GMT

# Experiment performed on: 08/07/2024 - 15:33:51 GMT

# Same output for all test cases
