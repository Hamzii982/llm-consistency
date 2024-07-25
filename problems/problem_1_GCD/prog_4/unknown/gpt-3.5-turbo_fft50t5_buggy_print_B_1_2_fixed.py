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


# Result cached on: 08/02/2024 - 11:32:25 GMT
# Edit distance to buggy_program: 8

# Experiment performed on: 25/07/2024 - 10:28:21 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
