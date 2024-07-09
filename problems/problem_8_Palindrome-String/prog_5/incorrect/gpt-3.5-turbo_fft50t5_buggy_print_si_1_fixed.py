class Solution:
    def isPalindrome(self, S):
        def check(s, si, ri):
            if si >= ri:
                return 1
            print(si)
            if s[si] == s[ri]:
                return check(s, si + 1, ri - 1)
            return 0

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


# Result cached on: 08/02/2024 - 11:31:35 GMT
# Edit distance to buggy_program: 149

# Experiment performed on: 09/07/2024 - 14:08:07 GMT

# Expected output for 12_inp.txt:
# 1
# Actual output:
# 

# Reason: line 6, in check
#     print(si)
# RecursionError: maximum recursion depth exceeded while calling a Python object
# 
