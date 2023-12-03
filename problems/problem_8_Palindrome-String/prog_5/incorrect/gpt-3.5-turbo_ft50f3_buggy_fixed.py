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


# Result cached on: 02/12/2023 - 09:05:23 GMT

# Experiment performed on: 02/12/2023 - 09:45:21 GMT

# Expected output for 11_inp.txt:
# 0
# Actual output:
# 

# Reason: line 3, in isPalindrome
#     return check(S, 0, len(S) - 1)
#            ^^^^^
# NameError: name 'check' is not defined
# 
