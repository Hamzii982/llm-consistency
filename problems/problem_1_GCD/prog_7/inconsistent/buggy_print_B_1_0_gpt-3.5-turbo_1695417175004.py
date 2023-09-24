class Solution:
    def gcd(self, A, B):
        if B == 0:
            return A
        else:
            print(B)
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
# Line 6, column 13: inserted print(B)

# Experiment performed on: 22/09/2023 - 21:12:55 GMT

# Initial set of fixes:
# Line 7: change B % A into A % B

# Set of fixes for the mutation:
# Line 6: change B % A into A % B

# Reason: The model removed the inserted print statements
