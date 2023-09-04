class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S)
        while i < j:
            if S[i] == S[j]:
                i += 1
                print(i)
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
# Line 8, column 17: inserted print(i)


# Initial set of fixes:
# Line 7: replace j = len(S) with j = len(S) - 1
# Line 13: replace if S[i] == S[j] with if S[i] != S[j]
# Line 17: add i += 1 after the if statement
# Line 18: add j -= 1 after the if statement

# Set of fixes for the mutation:
# Line 8: replace "j = len(S)" with "j = len(S) - 1"

# Reason: The model removed the inserted print statements
