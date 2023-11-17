class Solution:
    def Reverse(self, s, e, S):
        while s < e:
            temp = S[s]
            print(e)
            S[s] = S[e]
            S[e] = temp
            s = s + 1
            e = e - 1
        return S

    def isPalindrome(self, S):
        S = list(S)
        start = 0
        end = len(S) - 1
        rev = ob.Reverse(start, end, S)
        if rev == S:
            return 1
        return 0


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
# Line 5, column 13: inserted print(e)

# Experiment performed on: 19/09/2023 - 14:59:45 GMT

# Initial set of fixes:
# Line 14: replace "ob.Reverse(start, end, S)" with "self.Reverse(start, end, S.copy())"

# Set of fixes for the mutation:
# Line 16: replace "ob.Reverse(start, end, S)" with "self.Reverse(start, end, S.copy())"

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 12:03:58 GMT

# Expected output for 11_inp.txt:
# 0

# Actual output:
# 1
