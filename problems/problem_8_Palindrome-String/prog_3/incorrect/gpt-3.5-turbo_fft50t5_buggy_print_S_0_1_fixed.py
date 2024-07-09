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


# Result cached on: 08/02/2024 - 11:30:40 GMT
# Edit distance to buggy_program: 3

# Experiment performed on: 09/07/2024 - 14:08:05 GMT

# Expected output for 12_inp.txt:
# 1
# Actual output:
# 

# Reason: timeout
