class Solution:
    def isPalindrome(self, S):
        print(S)
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S)):
            if S[i] != S[-i - 1]:
                return 0
        return 1


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Mutations:
# Line 3, column 9: inserted print(S)

# Experiment performed on: 22/09/2023 - 16:50:11 GMT

# Initial set of fixes:
# Line 4: change "len(S) % 2 != 0" into "len(S) // 2"

# Set of fixes for the mutation:
# none

# Reason: The model removed the inserted print statements
# The fixes for the mutated program are invalid and cannot be compared to the initial ones

# Experiment performed on: 17/11/2023 - 12:04:36 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output:
# 0
