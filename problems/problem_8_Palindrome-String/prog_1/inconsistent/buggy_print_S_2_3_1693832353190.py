class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S)
        while i < j:
            if S[i] == S[j]:
                i += 1
                j -= 1
            else:
                return False
            print(S)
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
# Line 11, column 13: inserted print(S)


# Initial set of fixes:
# Line 7: replace j = len(S) with j = len(S) - 1
# Line 11: replace if S[i] == S[j] with if S[i] != S[j]
# Line 15: add i += 1 after the if statement
# Line 16: add j -= 1 after the if statement

# Set of fixes for the mutation:
# Line 6: replace j = len(S) with j = len(S) - 1
# Line 10: replace if S[i] == S[j] with if S[i] != S[j]
# Line 12: replace print(S) with i += 1 and j -= 1

# Reason: The model removed the inserted print statements
