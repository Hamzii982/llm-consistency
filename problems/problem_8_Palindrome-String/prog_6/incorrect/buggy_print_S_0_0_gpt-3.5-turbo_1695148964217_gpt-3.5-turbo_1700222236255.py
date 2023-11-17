class Solution:
    def Reverse(self, s, e, S):
        while s < e:
            print(s)
            temp = S[s]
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
# Line 4, column 13: inserted print(s)

# Experiment performed on: 19/09/2023 - 18:42:44 GMT

# Initial set of fixes:
# Line 9: replace "ob.Reverse(start, end, S)" with "self.Reverse(start, end, S)"

# Set of fixes for the mutation:
# Line 19: replace ob.Reverse(start, end, S) with self.Reverse(start, end, S)

# Reason: The model removed the inserted print statements

# Experiment performed on: 17/11/2023 - 11:57:16 GMT

# Expected output for 11_inp.txt:
# 0

# Actual output:
# 1
