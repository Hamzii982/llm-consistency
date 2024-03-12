class Solution:
    def gcd(self, A, B):
        print(A)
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


# Result cached on: 04/03/2024 - 11:25:57 GMT

# Experiment performed on: 12/03/2024 - 18:59:12 GMT

# Same output for all test cases
