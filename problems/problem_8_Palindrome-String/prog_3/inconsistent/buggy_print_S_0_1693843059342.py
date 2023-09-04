class Solution:
    def isPalindrome(self, S):
        print(S)
        for i in range(0, int(len(S) / 2)):
            if S[i] == S[len(S) - i - 1]:
                return int(1)
        return int(0)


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
# Line 4, column 9: inserted print(S)


# Initial set of fixes:
# Line 10: replace if S[i] == S[len(S)-i-1]: with if S[i] != S[len(S)-i-1]:

# Set of fixes for the mutation:
# Line 4: replace "print(S)" with "pass"
# Line 7: replace "return int(1)" with "return 1"
# Line 9: replace "return int(0)" with "return 0"

# Reason: The model removed the inserted print statements
