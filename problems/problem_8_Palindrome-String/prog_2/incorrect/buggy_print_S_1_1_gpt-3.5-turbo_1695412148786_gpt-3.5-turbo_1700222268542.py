class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S)):
            if S[i] != S[-i - 1]:
                return 0
            print(S)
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
# Line 8, column 13: inserted print(S)

# Experiment performed on: 22/09/2023 - 19:49:08 GMT

# Initial set of fixes:
# Line 6: replace "for i in range(len(S)):" with "for i in range(len(S) // 2):"

# Set of fixes for the mutation:
# Line 8: change range(len(S)) into range(len(S) // 2)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:57:48 GMT

# Expected output for 12_inp.txt:
# 1

# Actual output: None 
# 

# Reason: timeout
