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


# Initial set of fixes:
# Line 13: replace rev = ob.Reverse(start, end, S) with rev = self.Reverse(start, end, S)

# Set of fixes for the mutation:
# Line 4: add "move s = s + 1" after line 7
# Line 5: add "move e = e - 1" after line 8
# Line 9: replace "ob.Reverse(start, end, S)" with "self.Reverse(start, end, S)"

# Reason: The model removed the inserted print statements
