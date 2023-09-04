class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S)):
            print(i)
            if S[i] != S[-i - 1]:
                return 0
        return 1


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
# Line 6, column 13: inserted print(i)


# Initial set of fixes:
# Line 6: replace "range(len(S))" with "range(len(S) // 2)"
# Line 9: replace "return 0" with "return 1"
# Line 11: replace "return 1" with "return 0"

# Set of fixes for the mutation:
# Line 6: replace "range(len(S))" with "range(len(S) // 2)"
# Line 7: replace "print(i)" with "if S[i] != S[-i - 1]:"
# Line 9: replace "return 0" with "return 1"

# Reason: The model removed the inserted print statements
