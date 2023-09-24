class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S)
        while i < j:
            if S[i] == S[j]:
                i += 1
                print(i)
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
# Line 8, column 17: inserted print(i)

# Experiment performed on: 22/09/2023 - 19:48:08 GMT

# Initial set of fixes:
# Line 6: replace j = len(S) with j = len(S) - 1

# Set of fixes for the mutation:
# Line 5: replace "j = len(S)" with "j = len(S) - 1"

# Reason: The model removed the inserted print statements
