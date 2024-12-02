class Solution:

    def isPalindrome(self, renamed_S):
        if len(renamed_S) % 2 != 0:
            return 0
        for i in range(len(renamed_S)):
            if renamed_S[i] != renamed_S[-i - 1]:
                return 0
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
# Renamed S to renamed_S
