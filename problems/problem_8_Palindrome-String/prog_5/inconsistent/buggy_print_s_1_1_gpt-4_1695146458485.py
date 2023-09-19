def check(s, si, ri):
    if si >= ri:
        return 1
    if s[si] == s[ri]:
        check(s, si + 1, ri - 1)
        print(s)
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
# Line 6, column 9: inserted print(s)

# Experiment performed on: 19/09/2023 - 18:00:58 GMT

# Initial set of fixes:
# Line 6: add "return" before "check(s, si + 1, ri - 1)"

# Set of fixes for the mutation:
# Line 6: replace check(s, si + 1, ri - 1) with return check(s, si + 1, ri - 1)

# Reason: The model removed the inserted print statements
