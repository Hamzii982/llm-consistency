def check(s, si, ri):
    if si >= ri:
        return 1
    if s[si] == s[ri]:
        return check(s, si + 1, ri - 1)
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


# Result cached on: 25/11/2023 - 21:10:48 GMT
# Edit distance: 15

# Experiment performed on: 27/11/2023 - 11:21:36 GMT

# Expected output for 12_inp.txt:
# 1

# Actual output: None 
# 

# Reason: Traceback (most recent call last):
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_8_Palindrome-String/prog_5/cached/gpt-3.5-turbo_ff1_buggy_print_si_1_0_fixed.py", line 20, in <module>
#     answer = ob.isPalindrome(S)
#              ^^^^^^^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_8_Palindrome-String/prog_5/cached/gpt-3.5-turbo_ff1_buggy_print_si_1_0_fixed.py", line 11, in isPalindrome
#     return check(S, 0, len(S) - 1)
#            ^^^^^^^^^^^^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_8_Palindrome-String/prog_5/cached/gpt-3.5-turbo_ff1_buggy_print_si_1_0_fixed.py", line 5, in check
#     return check(s, si + 1, ri - 1)
#            ^^^^^^^^^^^^^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_8_Palindrome-String/prog_5/cached/gpt-3.5-turbo_ff1_buggy_print_si_1_0_fixed.py", line 5, in check
#     return check(s, si + 1, ri - 1)
#            ^^^^^^^^^^^^^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_8_Palindrome-String/prog_5/cached/gpt-3.5-turbo_ff1_buggy_print_si_1_0_fixed.py", line 5, in check
#     return check(s, si + 1, ri - 1)
#            ^^^^^^^^^^^^^^^^^^^^^^^^
#   [Previous line repeated 995 more times]
# RecursionError: maximum recursion depth exceeded
# 
