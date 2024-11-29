class Solution:

    def isPalindrome(self, S):
        for renamed_i in range(0, int(len(S) / 2)):
            if S[renamed_i] == S[len(S) - renamed_i - 1]:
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
# Renamed i to renamed_i
