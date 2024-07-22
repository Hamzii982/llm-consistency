class Solution:
    def gcd(self, A, B):
        while A != 0 and B != 0:
            if A > B:
                A = A % B
            else:
                B = B % A
            print(A, B)
        return A if B == 0 else B


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Result cached on: 04/03/2024 - 11:26:30 GMT
# Edit distance to buggy_program: 20

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
