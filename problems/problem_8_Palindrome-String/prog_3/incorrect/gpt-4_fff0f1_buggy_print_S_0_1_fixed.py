class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            if S[i] != S[len(S) - i - 1]:
                return int(0)
            print(S)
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


# Result cached on: 09/02/2024 - 15:35:09 GMT
# Edit distance: 60

# Experiment performed on: 08/04/2024 - 12:17:53 GMT

# Expected output for 15_inp.txt:
# 0
# Actual output:
# 

# Reason: timeout
