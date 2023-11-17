def check(s, si, ri):
    print(si)
    if si >= ri:
        return 1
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
# Line 2, column 5: inserted print(si)

# Experiment performed on: 19/09/2023 - 18:01:18 GMT

# Initial set of fixes:
# Line 6: add "return" before "check(s, si + 1, ri - 1)"

# Set of fixes for the mutation:
# Line 2: remove print(si)
# Line 6: replace check(s, si + 1, ri - 1) with return check(s, si + 1, ri - 1)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:04:37 GMT

# Expected output for 10_inp.txt:
# 1

# Actual output:
# 0
