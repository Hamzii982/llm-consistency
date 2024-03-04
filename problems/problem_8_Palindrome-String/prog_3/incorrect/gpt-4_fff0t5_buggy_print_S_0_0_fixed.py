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


# Result cached on: 09/02/2024 - 15:34:32 GMT
# Edit distance: 60

# Experiment performed on: 01/03/2024 - 21:25:55 GMT

# Expected output for 12_inp.txt:
# 1
# Actual output:
# 

# Reason: timeout
