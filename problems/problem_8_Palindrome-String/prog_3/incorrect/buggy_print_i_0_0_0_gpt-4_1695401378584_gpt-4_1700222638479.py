class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            if S[i] == S[len(S) - i - 1]:
                print(i)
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
# Line 5, column 17: inserted print(i)

# Experiment performed on: 22/09/2023 - 16:49:38 GMT

# Initial set of fixes:
# Line 3: replace "if S[i] == S[len(S) - i - 1]:" with "if S[i] != S[len(S) - i - 1]:"

# Set of fixes for the mutation:
# Line 5: replace "if S[i] == S[len(S) - i - 1]:" with "if S[i] != S[len(S) - i - 1]:"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:03:58 GMT

# Expected output for 13_inp.txt:
# 0

# Actual output:
# 1
