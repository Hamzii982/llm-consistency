def check(s, si, ri):
    if si >= ri:
        return 1
    if s[si] == s[ri]:
        return check(s, si + 1, ri - 1)
    return 0


class Solution:
    def isPalindrome(self, S):
        return check(S, 0, len(S) - 1)


# Result cached on: 17/09/2023 - 22:16:54 GMT
