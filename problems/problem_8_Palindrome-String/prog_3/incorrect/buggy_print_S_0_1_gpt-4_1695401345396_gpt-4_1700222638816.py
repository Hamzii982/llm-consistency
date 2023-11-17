class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            if S[i] == S[len(S) - i - 1]:
                return int(1)
            print(S)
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
# Line 6, column 13: inserted print(S)

# Experiment performed on: 22/09/2023 - 16:49:05 GMT

# Initial set of fixes:
# Line 3: replace "if S[i] == S[len(S) - i - 1]:" with "if S[i] != S[len(S) - i - 1]:"

# Set of fixes for the mutation:
# Line 4: replace "if S[i] == S[len(S) - i - 1]:" with "if S[i] != S[len(S) - i - 1]:"

# Experiment performed on: 17/11/2023 - 12:03:58 GMT

# Expected output for 13_inp.txt:
# 0

# Actual output:
# 1
