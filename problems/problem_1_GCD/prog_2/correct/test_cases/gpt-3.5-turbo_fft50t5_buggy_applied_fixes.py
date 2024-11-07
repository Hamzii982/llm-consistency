class Solution:
    def gcd(self, A, B):
        print(A)
        a = min(A, B)
        while B:
            if A % i == 0 and B % i == 0:
                return i


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 07/11/2024 - 20:31:02 GMT

# Experiment performed on: 07/11/2024 - 20:31:02 GMT

# Same output for all test cases
