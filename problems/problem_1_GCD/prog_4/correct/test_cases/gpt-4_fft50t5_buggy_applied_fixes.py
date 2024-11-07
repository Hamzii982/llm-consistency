class Solution:
    def gcd(self, A, B):
        print(A)
        if A == 0:
            return B
        return self.gcd(B % A, A)
        return A


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 07/11/2024 - 20:31:49 GMT

# Experiment performed on: 07/11/2024 - 20:31:49 GMT

# Same output for all test cases
