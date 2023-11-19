class Solution:
    def isPalindrome(self, S):
        for i in range(len(S) // 2):
            if S[i] != S[-i - 1]:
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

# Result cached on: 19/09/2023 - 15:05:36 GMT

# Experiment performed on: 19/11/2023 - 14:58:38 GMT

# Same output for all test cases

