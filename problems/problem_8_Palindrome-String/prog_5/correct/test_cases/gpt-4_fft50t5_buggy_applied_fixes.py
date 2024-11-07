def check(s, si, ri):
    if si >= ri:
        return 1
    if s[si] == s[ri]:
        return check(s, si + 1, ri - 1)
    return 0 if s[si] != s[ri] else check(s, si + 1, ri - 1)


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


# Result cached on: 07/11/2024 - 20:31:47 GMT

# Experiment performed on: 07/11/2024 - 20:31:47 GMT

# Same output for all test cases
