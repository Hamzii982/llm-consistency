class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S)
        while i < j:
            if S[i] == S[j]:
                i += 1
                j -= 1
            else:
                print(j)
                return False
        return True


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
# Line 10, column 17: inserted print(j)

# Experiment performed on: 19/09/2023 - 15:01:30 GMT

# Initial set of fixes:
# Line 3: replace j = len(S) with j = len(S) - 1

# Set of fixes for the mutation:
# Line 4: replace j = len(S) with j = len(S) - 1

# Experiment performed on: 17/11/2023 - 12:03:58 GMT

# Expected output for 10_inp.txt:
# 1

# Actual output: None 
# 

# Reason: Traceback (most recent call last):
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_8_Palindrome-String/prog_1/inconsistent/buggy_print_j_2_2_0_gpt-4_1695135690906.py", line 21, in <module>
#     answer = ob.isPalindrome(S)
#              ^^^^^^^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_8_Palindrome-String/prog_1/inconsistent/buggy_print_j_2_2_0_gpt-4_1695135690906.py", line 6, in isPalindrome
#     if S[i] == S[j]:
#                ~^^^
# IndexError: string index out of range
# 
