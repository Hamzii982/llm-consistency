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


# Result cached on: 09/02/2024 - 15:48:13 GMT
# Edit distance: 46

# Experiment performed on: 01/03/2024 - 21:28:08 GMT

# Same output for all test cases
