class Solution:

    def Reverse(self, s, renamed_e, S):
        while s < renamed_e:
            temp = S[s]
            S[s] = S[renamed_e]
            S[renamed_e] = temp
            s = s + 1
            renamed_e = renamed_e - 1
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
# Renamed e to renamed_e
