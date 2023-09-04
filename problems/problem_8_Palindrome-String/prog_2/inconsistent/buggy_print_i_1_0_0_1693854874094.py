class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S)):
            if S[i] != S[-i - 1]:
                print(i)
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
# Line 7, column 17: inserted print(i)


# Initial set of fixes:
# Line 13: replace "range(len(S))" with "range(len(S) // 2)"
# Line 18: replace "return 0" with "return 1"
# Line 20: replace "return 1" with "return 0"

# Set of fixes for the mutation:
# Line 7: replace "range(len(S))" with "range(len(S) // 2)"
# Line 9: replace "print(i)" with "return 0"

# Reason: The model removed the inserted print statements
