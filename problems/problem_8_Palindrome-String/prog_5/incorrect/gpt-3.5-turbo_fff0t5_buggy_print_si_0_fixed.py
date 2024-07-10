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


# Result cached on: 29/01/2024 - 21:04:43 GMT
# Edit distance to buggy_program: 141

# Experiment performed on: 09/07/2024 - 17:47:03 GMT

# Expected output for 10_inp.txt:
# 1
# Actual output:
# 

# Reason: line 3, in isPalindrome
#     return check(S, 0, len(S) - 1)
#            ^^^^^
# NameError: name 'check' is not defined
# 
