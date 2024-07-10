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


# Result cached on: 08/07/2024 - 11:20:04 GMT
# Edit distance to buggy_program: 86

# Experiment performed on: 09/07/2024 - 17:50:06 GMT

# Expected output for 12_inp.txt:
# 1
# Actual output:
# 

# Reason: line repeated 995 more times]
# RecursionError: maximum recursion depth exceeded
# 
