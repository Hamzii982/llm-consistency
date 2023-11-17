class Solution:
    def gcd(self, A, B):
        print(B)
        a = min(A, B)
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
# Line 3, column 9: inserted print(B)

# Experiment performed on: 22/09/2023 - 21:15:15 GMT

# Initial set of fixes:
# Line 6: change "a + 1" into "a"
# Line 7: change "1" into "0"

# Set of fixes for the mutation:
# Line 3: remove "print(B)"
# Line 6: change "a + 1" into "a"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:58:15 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output: None 
# 

# Reason: timeout
