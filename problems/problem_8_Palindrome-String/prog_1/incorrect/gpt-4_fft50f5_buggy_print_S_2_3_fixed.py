class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S) - 1
        while i < j:
            if S[i] == S[j]:
                i += 1
                j -= 1
            else:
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


# Result cached on: 04/03/2024 - 11:22:46 GMT
# Edit distance: 2

# Experiment performed on: 08/04/2024 - 12:20:09 GMT

# Expected output for 15_inp.txt:
# 0
# Actual output:
# 

# Reason: timeout
