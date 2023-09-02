def check(s, si, ri):
    if si >= ri:
        print(s)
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
# Line 3, column 9: inserted print(s)


# Initial set of fixes:
# Line 12: replace check(S, 0, len(S)-1) with self.check(S, 0, len(S)-1)

# Set of fixes for the mutation:
# Line 3: replace "def check(s, si, ri):" with "def check(s, si, ri) -> int:"
# Line 4: add "if si >= ri: return 1"
# Line 5: add "if s[si] == s[ri]: return check(s, si + 1, ri - 1)"
# Line 9: replace "class Solution:" with "class Solution:"
# Line 11: replace "def isPalindrome(self, S):" with "def isPalindrome(self, S) -> int:"
# Line 12: replace "return check(S, 0, len(S) - 1)" with "return check(S, 0, len(S) - 1)"
