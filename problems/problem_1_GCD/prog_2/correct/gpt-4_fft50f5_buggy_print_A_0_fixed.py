class Solution:
    def gcd(self, A, B):
        print(A)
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


# Result cached on: 04/03/2024 - 11:29:19 GMT
# Edit distance: 46

# Experiment performed on: 08/04/2024 - 12:23:09 GMT

# Same output for all test cases
