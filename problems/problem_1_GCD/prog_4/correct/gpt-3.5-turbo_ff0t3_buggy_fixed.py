class Solution:
    def gcd(self, A, B):
        if A == 0:
            return B
        return self.gcd(B % A, A)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 25/11/2023 - 21:25:03 GMT
# Edit distance: 105

# Experiment performed on: 04/12/2023 - 14:12:28 GMT

# Same output for all test cases
