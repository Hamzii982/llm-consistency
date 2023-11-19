class Solution:
    def gcd(self, A, B):
        if A == 0:
            return B
        else:
            return self.gcd(B % A, A)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends

# Result cached on: 19/09/2023 - 18:01:49 GMT

# Experiment performed on: 19/11/2023 - 14:58:39 GMT

# Same output for all test cases

