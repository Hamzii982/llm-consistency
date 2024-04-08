class Solution:
    def gcd(self, A, B):
        if B == 0:
            return A
        else:
            return self.gcd(B, A % B)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 29/01/2024 - 21:04:54 GMT
# Edit distance: 23

# Experiment performed on: 08/04/2024 - 12:14:15 GMT

# Same output for all test cases
