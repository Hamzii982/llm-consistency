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

# Experiment performed on: 19/09/2023 - 18:43:57 GMT

# Initial set of fixes:
# Line 6: replace "for i in range(len(S)):" with "for i in range(len(S) // 2):"

# Set of fixes for the mutation:
# Line 6: replace "range(len(S))" with "range(len(S) // 2)"

# Reason: The model removed the inserted print statements
