class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S) - 1
        while i < j:
            if S[i] != S[j]:
                return False
            i += 1
            j -= 1
        return True if len(S) <= 1 else False


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Result cached on: 02/12/2023 - 11:37:21 GMT

# Experiment performed on: 02/12/2023 - 15:28:10 GMT

# Expected output for 10_inp.txt:
# 1
# Actual output:
# False
