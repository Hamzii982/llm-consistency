class Solution:
    def gcd(self, A, B):
        if A > B:
            A, B = (B, A)
        while B % A:
            A, B = (B % A, A)
            if A > B:
                A, B = (B, A)
            print(B)
        return A


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 29/01/2024 - 21:05:28 GMT
# Edit distance: 36

# Experiment performed on: 09/02/2024 - 22:26:18 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
