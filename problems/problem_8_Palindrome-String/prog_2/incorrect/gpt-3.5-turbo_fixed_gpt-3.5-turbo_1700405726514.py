class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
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

# Result cached on: 19/09/2023 - 18:43:51 GMT

# Experiment performed on: 19/11/2023 - 14:55:26 GMT

# Expected output for 14_inp.txt:
# 1

# Actual output:
# 0
