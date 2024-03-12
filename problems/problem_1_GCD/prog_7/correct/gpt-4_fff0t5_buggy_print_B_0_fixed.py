class Solution:
    def gcd(self, A, B):
        print(B)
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


# Result cached on: 09/02/2024 - 15:40:00 GMT

# Experiment performed on: 12/03/2024 - 19:01:31 GMT

# Same output for all test cases
