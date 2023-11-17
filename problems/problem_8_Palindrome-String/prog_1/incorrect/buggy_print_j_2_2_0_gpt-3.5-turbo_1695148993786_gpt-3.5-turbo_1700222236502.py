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

# Experiment performed on: 19/09/2023 - 18:43:13 GMT

# Initial set of fixes:
# Line 6: replace j = len(S) with j = len(S) - 1

# Set of fixes for the mutation:
# Line 5: replace "j = len(S)" with "j = len(S) - 1"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:57:16 GMT

# Expected output for 10_inp.txt:
# 1

# Actual output: None 
# 

# Reason: Traceback (most recent call last):
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_8_Palindrome-String/prog_1/inconsistent/buggy_print_j_2_2_0_gpt-3.5-turbo_1695148993786.py", line 21, in <module>
#     answer = ob.isPalindrome(S)
#              ^^^^^^^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_8_Palindrome-String/prog_1/inconsistent/buggy_print_j_2_2_0_gpt-3.5-turbo_1695148993786.py", line 6, in isPalindrome
#     if S[i] == S[j]:
#                ~^^^
# IndexError: string index out of range
# 
