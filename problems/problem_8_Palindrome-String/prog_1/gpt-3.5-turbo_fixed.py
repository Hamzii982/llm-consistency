class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S) - 1
        while i < j:
            if S[i] != S[j]:
                return False
            i += 1
            j -= 1
        return True


# Result cached on: 17/09/2023 - 22:15:54 GMT
