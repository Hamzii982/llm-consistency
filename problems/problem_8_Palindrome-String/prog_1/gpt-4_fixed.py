class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S) - 1
        while i < j:
            if S[i] == S[j]:
                i += 1
                j -= 1
            else:
                return False
        return True


# Result cached on: 19/09/2023 - 15:01:10 GMT
