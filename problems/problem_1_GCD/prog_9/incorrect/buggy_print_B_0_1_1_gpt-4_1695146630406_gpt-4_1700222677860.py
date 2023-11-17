class Solution:
    def gcd(self, A, B):
        while A != 0 and B != 0:
            if A > B:
                A = A % B
                print(B)
            else:
                B = B % A
        return B


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Line 8, column 17: inserted print(B)

# Experiment performed on: 19/09/2023 - 18:03:50 GMT

# Initial set of fixes:
# Line 7: replace "return B" with "return A if B == 0 else B"

# Set of fixes for the mutation:
# Line 9: replace "return B" with "return A if B == 0 else B"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:04:37 GMT

# Expected output for 11_inp.txt:
# 526

# Actual output:
# 0
