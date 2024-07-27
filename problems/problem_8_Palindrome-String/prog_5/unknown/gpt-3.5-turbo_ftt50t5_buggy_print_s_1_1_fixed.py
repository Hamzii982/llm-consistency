class Solution:
    def check(self, s, si, ri):
        if si >= ri:
            return 1
        if s[si] == s[ri]:
            return self.check(s, si + 1, ri - 1)
        return 0

    def isPalindrome(self, S):
        return self.check(S, 0, len(S) - 1)


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Result cached on: 08/07/2024 - 11:20:32 GMT
# Edit distance to buggy_program: 89

# Experiment performed on: 27/07/2024 - 08:13:56 GMT

# Validation is not applicable, since the LLM did not generate any fixed program
