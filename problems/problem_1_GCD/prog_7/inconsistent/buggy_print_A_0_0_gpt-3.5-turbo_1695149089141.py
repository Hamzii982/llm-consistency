class Solution:
    def gcd(self, A, B):
        if B == 0:
            print(A)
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
# Line 4, column 13: inserted print(A)

# Experiment performed on: 19/09/2023 - 18:44:49 GMT

# Initial set of fixes:
# Line 6: change B % A into A % B

# Set of fixes for the mutation:
# Line 4: remove print(A)
# Line 8: change B % A into A % B

# Reason: The model removed the inserted print statements
