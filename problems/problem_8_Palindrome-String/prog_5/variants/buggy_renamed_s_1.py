def check(renamed_s, si, ri):
    if si >= ri:
        return 1
    if renamed_s[si] == renamed_s[ri]:
        check(renamed_s, si + 1, ri - 1)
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
# Renamed s to renamed_s
