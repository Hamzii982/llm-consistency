def check(s, si, ri):
    if si >= ri:
        return 1
    print(si)
    if s[si] == s[ri]:
        check(s, si + 1, ri - 1)
    return 0


class Solution:
    def isPalindrome(self, S):
        return check(S, 0, len(S) - 1)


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
# Line 4, column 5: inserted print(si)

# Experiment performed on: 19/09/2023 - 18:44:25 GMT

# Initial set of fixes:
# Line 6: add return before check(s, si + 1, ri - 1)

# Set of fixes for the mutation:
# none

# Reason: The model removed the inserted print statements
# The fixes for the mutated program are invalid and cannot be compared to the initial ones

# Experiment performed on: 17/11/2023 - 11:57:50 GMT

# Expected output for 10_inp.txt:
# 1

# Actual output:
# 0
