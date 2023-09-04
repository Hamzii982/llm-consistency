class Solution:
    def isPalindrome(self, S):
        print(S)
        i = 0
        j = len(S)
        while i < j:
            if S[i] == S[j]:
                i += 1
                j -= 1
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
# Line 3, column 9: inserted print(S)


# Initial set of fixes:
# Line 8: replace j = len(S) with j = len(S) - 1
# Line 14: replace if S[i] == S[j] with if S[i] != S[j]
# Line 18: add i += 1 after the if statement
# Line 19: add j -= 1 after the if statement

# Set of fixes for the mutation:
# Line 7: replace "==" with "!="
# Line 9: replace "i += 1" with "i += 1"
# Line 10: replace "j -= 1" with "j -= 1"

# Reason: The model removed the inserted print statements
