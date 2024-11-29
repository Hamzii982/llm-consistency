class Solution:

    def Reverse(self, s, e, renamed_S):
        while s < e:
            temp = renamed_S[s]
            renamed_S[s] = renamed_S[e]
            renamed_S[e] = temp
            s = s + 1
            e = e - 1
        return renamed_S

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
# Renamed S to renamed_S
