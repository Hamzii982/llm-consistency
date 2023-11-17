class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            print(S)
            return 0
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
# Line 4, column 13: inserted print(S)

# Experiment performed on: 19/09/2023 - 18:44:07 GMT

# Initial set of fixes:
# Line 6: replace "for i in range(len(S)):" with "for i in range(len(S) // 2):"

# Set of fixes for the mutation:
# Line 4: remove print(S)
# Line 9: replace range(len(S)) with range(len(S) // 2)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:57:49 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output:
# 0
