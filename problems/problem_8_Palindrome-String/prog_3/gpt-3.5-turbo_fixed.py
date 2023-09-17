class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            if S[i] != S[len(S) - i - 1]:
                return int(0)
        return int(1)


# Result cached on: 17/09/2023 - 22:16:05 GMT
