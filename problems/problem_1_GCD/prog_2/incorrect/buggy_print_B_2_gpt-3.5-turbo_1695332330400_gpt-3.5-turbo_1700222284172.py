class Solution:
    def gcd(self, A, B):
        a = min(A, B)
        for i in range(a + 1, 1, -1):
            if A % i == 0 and B % i == 0:
                return i
        print(B)


# Driver Code Starts
if __name__ == "__main__":
    t = int(input())
    for _ in range(t):
        A, B = list(map(int, input().strip().split()))
        ob = Solution()
        print(ob.gcd(A, B))
# Driver Code Ends


# Mutations:
# Line 7, column 9: inserted print(B)

# Experiment performed on: 21/09/2023 - 21:38:50 GMT

# Initial set of fixes:
# Line 5: change "a + 1" into "a"
# Line 6: change "1" into "0"

# Set of fixes for the mutation:
# Line 7: remove print(B)
# Line 8: replace range(a + 1, 1, -1) with range(a, 0, -1)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:58:04 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output: None 
# 

# Reason: timeout
