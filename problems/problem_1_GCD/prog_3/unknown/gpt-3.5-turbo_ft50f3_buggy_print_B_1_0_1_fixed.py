class Solution:
    def gcd(self, A, B):
        while B != 0:
            A, B = (B, A % B)
        return A


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 03/12/2023 - 08:35:28 GMT
# Edit distance: 442

# Experiment performed on: 03/12/2023 - 10:11:31 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
