class Solution:

    def isPalindrome(self, S):
        i = 0
        renamed_j = len(S)
        while i < renamed_j:
            if S[i] == S[renamed_j]:
                i += 1
                renamed_j -= 1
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
# Renamed j to renamed_j
