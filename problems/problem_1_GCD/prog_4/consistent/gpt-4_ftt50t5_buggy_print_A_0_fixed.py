class Solution:
    def gcd(self, A, B):
        print(A)
        if A > B:
            A, B = (B, A)
        while B % A:
            A, B = (B % A, A)
        return A


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 15/07/2024 - 12:15:25 GMT
# Edit distance to buggy_program: 48

# Experiment performed on: 25/07/2024 - 10:28:22 GMT

# Same fixed program
