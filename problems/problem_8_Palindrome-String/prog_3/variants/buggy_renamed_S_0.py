class Solution:

    def isPalindrome(self, renamed_S):
        for i in range(0, int(len(renamed_S) / 2)):
            if renamed_S[i] == renamed_S[len(renamed_S) - i - 1]:
                return int(1)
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
# Renamed S to renamed_S
