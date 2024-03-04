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


# Result cached on: 09/02/2024 - 15:42:45 GMT
# Edit distance: 121

# Experiment performed on: 04/03/2024 - 13:17:56 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
