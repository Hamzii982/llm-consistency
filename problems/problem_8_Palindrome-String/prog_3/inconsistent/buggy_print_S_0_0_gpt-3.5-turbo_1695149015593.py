class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            print(S)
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
# Line 5, column 13: inserted print(S)

# Experiment performed on: 19/09/2023 - 18:43:35 GMT

# Initial set of fixes:
# Line 4: replace "return int(1)" with "return int(0)"

# Set of fixes for the mutation:
# Line 5: remove print(S)
# Line 7: replace int(1) with int(0)

# Reason: The model removed the inserted print statements
