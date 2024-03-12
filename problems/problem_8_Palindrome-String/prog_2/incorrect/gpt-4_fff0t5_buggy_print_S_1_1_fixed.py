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


# Result cached on: 09/02/2024 - 15:36:25 GMT

# Experiment performed on: 12/03/2024 - 19:01:27 GMT

# Expected output for 15_inp.txt:
# 0
# Actual output:
# 

# Reason: timeout
