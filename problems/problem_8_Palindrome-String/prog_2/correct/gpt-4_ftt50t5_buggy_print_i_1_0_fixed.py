class Solution:
    def isPalindrome(self, S):
        for i in range(len(S)):
            print(i)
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


# Result cached on: 15/07/2024 - 12:08:13 GMT

# Experiment performed on: 15/07/2024 - 14:13:42 GMT

# Same output for all test cases
