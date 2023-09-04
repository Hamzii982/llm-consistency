class Solution:
    def Reverse(self, s, e, S):
        while s < e:
            temp = S[s]
            S[s] = S[e]
            print(temp)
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
# Line 6, column 13: inserted print(temp)


# Initial set of fixes:
# Line 17: replace rev = ob.Reverse(start, end, S) with rev = self.Reverse(start, end, S)

# Set of fixes for the mutation:
# Line 6: replace "print(temp)" with "temp = S[s]"
# Line 15: replace "rev = ob.Reverse(start, end, S)" with "rev = self.Reverse(start, end, S)"

# Reason: The model removed the inserted print statements
