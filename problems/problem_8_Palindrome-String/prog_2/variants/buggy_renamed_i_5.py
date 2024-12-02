class Solution:

    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        for renamed_i in range(len(S)):
            if S[renamed_i] != S[-renamed_i - 1]:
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
# Renamed i to renamed_i
