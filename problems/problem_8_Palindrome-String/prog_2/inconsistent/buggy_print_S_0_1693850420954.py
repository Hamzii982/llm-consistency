class Solution:
    def isPalindrome(self, S):
        print(S)
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S)):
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
# Line 3, column 9: inserted print(S)


# Initial set of fixes:
# Line 10: replace "range(len(S))" with "range(len(S) // 2)"
# Line 15: replace "return 0" with "return 1"
# Line 17: replace "return 1" with "return 0"

# Set of fixes for the mutation:
# Line 6: replace "for i in range(len(S)):" with "for i in range(len(S) // 2):"
# Line 8: replace "return 0" with "return 1"
# Line 10: replace "return 1" with "return 0"

# Reason: The model removed the inserted print statements
