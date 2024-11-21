def check(s, si, renamed_ri):
    if si >= renamed_ri:
        return 1
    if s[si] == s[renamed_ri]:
        check(s, si + 1, renamed_ri - 1)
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
# Renamed ri to renamed_ri
