class Solution:
    def isPalindrome(self, S):
        for i in range(len(S) // 2):
            if S[i] != S[-i - 1]:
                return 0
            print(S)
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


# Result cached on: 04/03/2024 - 11:23:19 GMT
# Edit distance: 28

# Experiment performed on: 05/03/2024 - 16:02:05 GMT

# Expected output for 15_inp.txt:
# 0
# Actual output:
# 

# Reason: timeout
