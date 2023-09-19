class Solution:
    def gcd(self, A, B):
        print(A)
        if B == 0:
            return A
        else:
            return self.gcd(A, B % A)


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

# Experiment performed on: 19/09/2023 - 18:02:04 GMT

# Initial set of fixes:
# Line 3: replace "if B == 0:" with "if A == 0:"
# Line 5: replace "return self.gcd(A, B % A)" with "return self.gcd(B % A, A)"

# Set of fixes for the mutation:
# Line 4: replace "if B == 0:" with "if A == 0:"
# Line 6: replace "return self.gcd(A, B % A)" with "return self.gcd(B % A, A)"
