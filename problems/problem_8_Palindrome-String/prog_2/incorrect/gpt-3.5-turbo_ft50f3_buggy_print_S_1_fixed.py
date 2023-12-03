class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S) // 2):
            if S[i] != S[-i - 1]:
                return 0
        return 1 if len(S) <= 1 else 0


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Result cached on: 02/12/2023 - 09:04:57 GMT

# Experiment performed on: 02/12/2023 - 09:45:21 GMT

# Expected output for 10_inp.txt:
# 1
# Actual output:
# 0
