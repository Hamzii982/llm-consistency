class Solution:
    def gcd(self, A, B):
        print(A)
        while A != 0 and B != 0:
            if A > B:
                A = A % B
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
# Line 3, column 9: inserted print(A)

# Experiment performed on: 22/09/2023 - 21:13:07 GMT

# Initial set of fixes:
# Line 7: change A != 0 and B != 0 into A != 0 or B != 0
# Line 9: replace A = A % B with A, B = B, A % B
# Line 11: replace return B with return A + B

# Set of fixes for the mutation:
# none

# Reason: The model removed the inserted print statements
# The fixes for the mutated program are invalid and cannot be compared to the initial ones

# Experiment performed on: 17/11/2023 - 11:57:50 GMT

# Expected output for 11_inp.txt:
# 526

# Actual output:
# 0
