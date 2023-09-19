class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            if S[i] == S[len(S) - i - 1]:
                print(S)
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
# Line 6, column 17: inserted print(S)

# Experiment performed on: 19/09/2023 - 15:04:57 GMT

# Initial set of fixes:
# Line 3: replace "if S[i] == S[len(S) - i - 1]:" with "if S[i] != S[len(S) - i - 1]:"

# Set of fixes for the mutation:
# Line 6: replace "if S[i] == S[len(S) - i - 1]:" with "if S[i] != S[len(S) - i - 1]:"

# Reason: The model removed the inserted print statements
