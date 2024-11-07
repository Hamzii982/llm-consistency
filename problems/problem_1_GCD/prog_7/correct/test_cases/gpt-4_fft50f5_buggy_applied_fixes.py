class Solution:
    def gcd(self, A, B):
        if A == 0:
            return A
        else:
            print(B)
            return self.gcd(B % A, A)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 07/11/2024 - 20:31:29 GMT

# Experiment performed on: 07/11/2024 - 20:31:29 GMT

# Same output for all test cases
