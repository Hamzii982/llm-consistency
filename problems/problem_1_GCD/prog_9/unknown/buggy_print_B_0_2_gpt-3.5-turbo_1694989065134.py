class Solution:
    def gcd(self, A, B):
        while A != 0 and B != 0:
            if A > B:
                A = A % B
            else:
                B = B % A
            print(B)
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
# Line 8, column 13: inserted print(B)

# Experiment performed on: 17/09/2023 - 22:17:45 GMT

# Initial set of fixes:
# Line 10: replace "return B" with "return A + B"

# Set of fixes for the mutation:
# none

# Reason: The model removed the inserted print statementsThe fixes for the mutated program are invalid and cannot be compared to the initial ones
