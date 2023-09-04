class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        print(S)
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
# Line 5, column 9: inserted print(S)


# Initial set of fixes:
# Line 11: replace "range(len(S))" with "range(len(S) // 2)"
# Line 16: replace "return 0" with "return 1"
# Line 18: replace "return 1" with "return 0"

# Set of fixes for the mutation:
# Line 9: replace "for i in range(len(S)):" with "for i in range(len(S) // 2):"

# Reason: The model removed the inserted print statements
