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


# Result cached on: 04/03/2024 - 11:23:00 GMT
# Edit distance: 60

# Experiment performed on: 05/03/2024 - 16:00:59 GMT

# Expected output for 15_inp.txt:
# 0
# Actual output:
# 

# Reason: timeout
