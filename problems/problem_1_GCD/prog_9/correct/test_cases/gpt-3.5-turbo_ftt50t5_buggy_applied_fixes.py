class Solution:
    def gcd(self, A, B):
        print(A)
        while A != 0 and B != 0:
            if A > B:
                A = A % B
            else:
                A = A % B
        return B


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 07/11/2024 - 20:31:14 GMT

# Experiment performed on: 07/11/2024 - 20:31:14 GMT

# Same output for all test cases
