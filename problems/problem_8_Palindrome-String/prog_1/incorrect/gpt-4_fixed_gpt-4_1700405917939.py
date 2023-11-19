class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S) - 1
        while i < j:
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

# Result cached on: 19/09/2023 - 15:01:10 GMT

# Experiment performed on: 19/11/2023 - 14:58:37 GMT

# Expected output for 10_inp.txt:
# 1

# Actual output:
# True
