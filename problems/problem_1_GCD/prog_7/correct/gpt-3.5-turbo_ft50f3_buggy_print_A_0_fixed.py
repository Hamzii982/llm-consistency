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


# Result cached on: 02/12/2023 - 09:07:19 GMT

# Experiment performed on: 02/12/2023 - 09:45:22 GMT

# Same output for all test cases
