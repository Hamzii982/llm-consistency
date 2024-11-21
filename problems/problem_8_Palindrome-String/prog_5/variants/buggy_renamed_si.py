def check(s, renamed_si, ri):
    if renamed_si >= ri:
        return 1
    if s[renamed_si] == s[ri]:
        check(s, renamed_si + 1, ri - 1)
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
# Renamed si to renamed_si
