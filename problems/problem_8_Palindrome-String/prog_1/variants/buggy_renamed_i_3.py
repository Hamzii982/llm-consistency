class Solution:

    def isPalindrome(self, S):
        renamed_i = 0
        j = len(S)
        while renamed_i < j:
            if S[renamed_i] == S[j]:
                renamed_i += 1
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
# Renamed i to renamed_i
