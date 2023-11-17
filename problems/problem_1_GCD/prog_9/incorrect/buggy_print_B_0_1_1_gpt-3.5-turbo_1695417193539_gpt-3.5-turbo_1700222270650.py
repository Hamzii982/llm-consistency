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

# Experiment performed on: 22/09/2023 - 21:13:13 GMT

# Initial set of fixes:
# Line 6: change A != 0 and B != 0 into A != 0 or B != 0
# Line 9: replace A = A % B with A, B = B, A % B
# Line 11: replace return B with return A + B

# Set of fixes for the mutation:
# Line 8: remove print(B)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:57:50 GMT

# Expected output for 11_inp.txt:
# 526

# Actual output:
# 0
