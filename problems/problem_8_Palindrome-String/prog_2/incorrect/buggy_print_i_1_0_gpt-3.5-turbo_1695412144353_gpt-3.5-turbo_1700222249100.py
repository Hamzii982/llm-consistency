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

# Experiment performed on: 22/09/2023 - 19:49:04 GMT

# Initial set of fixes:
# Line 7: replace "for i in range(len(S)):" with "for i in range(len(S) // 2):"

# Set of fixes for the mutation:
# Line 6: remove print(i)
# Line 9: change range(len(S)) into range(len(S) // 2)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:57:29 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output:
# 0
