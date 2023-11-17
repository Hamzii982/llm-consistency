class Solution:
    def gcd(self, A, B):
        a = min(A, B)
        for i in range(a + 1, 1, -1):
            print(i)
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
# Line 5, column 13: inserted print(i)

# Experiment performed on: 19/09/2023 - 18:46:38 GMT

# Initial set of fixes:
# Line 5: change "a + 1" into "a"
# Line 6: change "1" into "0"

# Set of fixes for the mutation:
# none

# Reason: The model removed the inserted print statements
# The fixes for the mutated program are invalid and cannot be compared to the initial ones

# Experiment performed on: 17/11/2023 - 11:58:25 GMT

# Expected output for 10_inp.txt:
# 32

# Actual output: None 
# 

# Reason: timeout
