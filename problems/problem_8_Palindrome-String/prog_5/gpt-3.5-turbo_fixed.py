class Solution:
    def isPalindrome(self, S):
        return check(S, 0, len(S) - 1)
