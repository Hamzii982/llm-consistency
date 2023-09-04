class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S)):
            if S[i] != S[-i - 1]:
                return 0
        print(S)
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
# Line 8, column 9: inserted print(S)


# Initial set of fixes:
# Line 12: replace "range(len(S))" with "range(len(S) // 2)"
# Line 17: replace "return 0" with "return 1"
# Line 19: replace "return 1" with "return 0"

# Set of fixes for the mutation:
# Line 8: replace "range(len(S))" with "range(len(S) // 2)"
# Line 10: replace "print(S)" with "return 1"

# Reason: The model removed the inserted print statements
