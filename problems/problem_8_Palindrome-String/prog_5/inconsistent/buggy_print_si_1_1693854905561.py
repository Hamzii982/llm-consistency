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


# Initial set of fixes:
# Line 11: replace check(S, 0, len(S)-1) with self.check(S, 0, len(S)-1)

# Set of fixes for the mutation:
# Line 4: add "def check(s, si, ri):"
# Line 5: add "    if si >= ri:"
# Line 6: add "        return 1"
# Line 7: add "    print(si)"
# Line 8: add "    if s[si] == s[ri]:"
# Line 9: add "        check(s, si + 1, ri - 1)"
# Line 10: add "    return 0"

# Reason: The model removed the inserted print statements
