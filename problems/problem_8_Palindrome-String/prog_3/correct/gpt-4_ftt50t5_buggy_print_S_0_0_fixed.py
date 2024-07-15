class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            print(S)
            if S[i] != S[len(S) - i - 1]:
                return int(0)
        return int(1)


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Result cached on: 15/07/2024 - 12:06:14 GMT

# Experiment performed on: 15/07/2024 - 14:12:28 GMT

# Same output for all test cases
