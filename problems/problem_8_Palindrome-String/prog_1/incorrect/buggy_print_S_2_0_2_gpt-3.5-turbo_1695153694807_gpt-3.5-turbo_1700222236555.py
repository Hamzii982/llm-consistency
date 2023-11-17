class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S)
        while i < j:
            if S[i] == S[j]:
                i += 1
                j -= 1
                print(S)
            else:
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
# Line 9, column 17: inserted print(S)

# Experiment performed on: 19/09/2023 - 20:01:34 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)

# Fixed program for the mutation:
# class Solution:
#     def isPalindrome(self, S):
#         i = 0
#         j = len(S) - 1
#         while i < j:
#             if S[i] != S[j]:
#                 return False
#             i += 1
#             j -= 1
#         return True
# 

# Experiment performed on: 17/11/2023 - 11:57:16 GMT

# Expected output for 10_inp.txt:
# 1

# Actual output: None 
# 

# Reason: Traceback (most recent call last):
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_8_Palindrome-String/prog_1/unknown/buggy_print_S_2_0_2_gpt-3.5-turbo_1695153694807.py", line 21, in <module>
#     answer = ob.isPalindrome(S)
#              ^^^^^^^^^^^^^^^^^^
#   File "/Users/alitovic/Documents/PycharmProjects/checkLLMs/problems/problem_8_Palindrome-String/prog_1/unknown/buggy_print_S_2_0_2_gpt-3.5-turbo_1695153694807.py", line 6, in isPalindrome
#     if S[i] == S[j]:
#                ~^^^
# IndexError: string index out of range
# 
