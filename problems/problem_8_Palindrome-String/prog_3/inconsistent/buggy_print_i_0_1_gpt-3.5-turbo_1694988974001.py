class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            if S[i] == S[len(S) - i - 1]:
                return int(1)
            print(i)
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
# Line 7, column 13: inserted print(i)

# Experiment performed on: 17/09/2023 - 22:16:14 GMT

# Initial set of fixes:
# Line 6: replace int(1) with int(0)

# Set of fixes for the mutation:
# Line 7: replace if S[i] == S[len(S) - i - 1]: with if S[i] != S[len(S) - i - 1]:

# Reason: The model removed the inserted print statements
