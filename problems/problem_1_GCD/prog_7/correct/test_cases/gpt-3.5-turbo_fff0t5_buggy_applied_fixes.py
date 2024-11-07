class Solution:
    def gcd(self, A, B):
        if B == 0:
            return A
        else:
            return self.gcd(A, B % A)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 07/11/2024 - 20:30:50 GMT

# Experiment performed on: 07/11/2024 - 20:30:50 GMT

# Same output for all test cases
