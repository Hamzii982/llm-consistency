class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            return 0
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


# Result cached on: 29/01/2024 - 20:59:47 GMT
# Edit distance to buggy_program: 5

# Experiment performed on: 09/07/2024 - 17:43:21 GMT

# Expected output for 12_inp.txt:
# 1
# Actual output:
# 

# Reason: timeout
