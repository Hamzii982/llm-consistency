class Solution:

    def Reverse(self, renamed_s, e, S):
        while renamed_s < e:
            temp = S[renamed_s]
            S[renamed_s] = S[e]
            S[e] = temp
            renamed_s = renamed_s + 1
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
# Renamed s to renamed_s
