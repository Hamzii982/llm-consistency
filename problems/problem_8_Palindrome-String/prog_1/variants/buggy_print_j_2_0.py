class Solution:

    def isPalindrome(self, S):
        i = 0
        j = len(S)
        while i < j:
            print(j)
            if S[i] == S[j]:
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
# Line 6, column 13: inserted print(j)
