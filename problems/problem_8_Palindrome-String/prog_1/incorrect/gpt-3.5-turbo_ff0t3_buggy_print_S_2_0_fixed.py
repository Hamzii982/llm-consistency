class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S) - 1
        while i < j:
            if S[i] != S[j]:
                return False
            i += 1
            j -= 1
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


# Result cached on: 25/11/2023 - 21:05:16 GMT
# Edit distance: 72

# Experiment performed on: 04/12/2023 - 14:12:11 GMT

# Expected output for 10_inp.txt:
# 1
# Actual output:
# True
