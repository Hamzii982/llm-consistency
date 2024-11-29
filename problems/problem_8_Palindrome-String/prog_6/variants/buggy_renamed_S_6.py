class Solution:

    def Reverse(self, s, e, S):
        while s < e:
            temp = S[s]
            S[s] = S[e]
            S[e] = temp
            s = s + 1
            e = e - 1
        return S

    def isPalindrome(self, renamed_S):
        renamed_S = list(renamed_S)
        start = 0
        end = len(renamed_S) - 1
        rev = ob.Reverse(start, end, renamed_S)
        if rev == renamed_S:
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
# Renamed S to renamed_S
