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


# Result cached on: 04/03/2024 - 11:24:52 GMT

# Experiment performed on: 10/07/2024 - 14:46:08 GMT

# Expected output for 11_inp.txt:
# 0
# Actual output:
# 

# Reason: line 3, in isPalindrome
#     return check(S, 0, len(S) - 1)
#            ^^^^^
# NameError: name 'check' is not defined
# 
