class Solution:

    def isPalindrome(self, renamed_S):
        i = 0
        j = len(renamed_S)
        while i < j:
            if renamed_S[i] == renamed_S[j]:
                i += 1
                j -= 1
            else:
                return False
        return True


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
