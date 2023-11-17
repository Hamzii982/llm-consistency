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
# Line 6, column 13: inserted print(i)

# Experiment performed on: 22/09/2023 - 19:48:40 GMT

# Initial set of fixes:
# Line 4: replace "return int(1)" with "return int(0)"

# Set of fixes for the mutation:
# Line 6: change int(1) into int(0)
# Line 6: change int(1) into int(0)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:57:16 GMT

# Expected output for 13_inp.txt:
# 0

# Actual output:
# 1
