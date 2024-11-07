class Solution:
    def gcd(self, A, B):
        if A > B:
            A, B = (B, A)
        while B % A:
            A = B % A
            if A > B:
                A, B = (B, A)
        print(B)
        return B


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 07/11/2024 - 20:31:01 GMT

# Experiment performed on: 07/11/2024 - 20:31:01 GMT

# Same output for all test cases
