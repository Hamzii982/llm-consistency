class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S)):
            print(S)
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
# Line 6, column 13: inserted print(S)


# Initial set of fixes:
# Line 8: replace "range(len(S))" with "range(len(S) // 2)"
# Line 13: replace "return 0" with "return 1"
# Line 15: replace "return 1" with "return 0"

# Set of fixes for the mutation:
# Line 6: replace "range(len(S))" with "range(len(S) // 2)"
# Line 7: replace "print(S)" with "if S[i] != S[-i - 1]:"
# Line 9: replace "return 0" with "return 1"

# Reason: The model removed the inserted print statements
