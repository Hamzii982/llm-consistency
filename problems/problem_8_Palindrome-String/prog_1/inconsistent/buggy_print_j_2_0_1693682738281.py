class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S)
        while i < j:
            print(j)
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
# Line 6, column 13: inserted print(j)


# Initial set of fixes:
# Line 9: replace j = len(S) with j = len(S) - 1
# Line 12: replace if S[i] == S[j] with if S[i] != S[j]
# Line 14: add i += 1 after the if statement
# Line 15: add j -= 1 after the if statement

# Set of fixes for the mutation:
# Line 6: replace j with len(S) - 1
