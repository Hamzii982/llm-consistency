class Solution:
    def gcd(self, A, B):
        a = min(A, B)
        print(a)
        for i in range(a + 1, 1, -1):
            if A % i == 0 and B % i == 0:
                return i


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Line 4, column 9: inserted print(a)


# Initial set of fixes:
# Line 6: change "a + 1" into "a"
# Line 7: change "1" into "0"

# Set of fixes for the mutation:
# Line 4: move print(a) before line 5

# Reason: The model removed the inserted print statements
