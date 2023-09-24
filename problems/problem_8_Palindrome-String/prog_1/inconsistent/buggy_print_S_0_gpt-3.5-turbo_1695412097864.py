class Solution:
    def isPalindrome(self, S):
        print(S)
        i = 0
        j = len(S)
        while i < j:
            if S[i] == S[j]:
                i += 1
                j -= 1
            else:
                return False
        return True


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

# Experiment performed on: 22/09/2023 - 19:48:17 GMT

# Initial set of fixes:
# Line 7: replace j = len(S) with j = len(S) - 1

# Set of fixes for the mutation:
# Line 6: replace "j = len(S)" with "j = len(S) - 1"

# Reason: The model removed the inserted print statements
