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

# Experiment performed on: 19/09/2023 - 18:10:37 GMT

# Initial set of fixes:
# Line 4: change "a + 1" into "a"

# Set of fixes for the mutation:
# Line 5: replace "range(a + 1, 1, -1)" with "range(a, 0, -1)"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:05:10 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output: None 
# 

# Reason: timeout
