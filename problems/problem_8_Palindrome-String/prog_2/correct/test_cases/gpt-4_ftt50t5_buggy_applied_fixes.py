class Solution:
    def isPalindrome(self, S):
        for i in range(len(S) // 2):
            return 0
        for i in range(len(S)):
            if S[i] != S[-i - 1]:
                return 0
            print(i)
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


# Result cached on: 07/11/2024 - 20:31:57 GMT

# Experiment performed on: 07/11/2024 - 20:31:57 GMT

# Same output for all test cases
