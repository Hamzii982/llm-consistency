class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            print(i)
            if S[i] == S[len(S) - i - 1]:
                return int(0)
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


# Result cached on: 07/11/2024 - 20:31:35 GMT

# Experiment performed on: 07/11/2024 - 20:31:35 GMT

# Same output for all test cases
