class Solution:
    def isPalindrome(self, S):
        if len(S) == 1:
            return 1
        for i in range(len(S) // 2):
            if S[i] != S[-i - 1]:
                return 0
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


# Result cached on: 08/02/2024 - 11:30:46 GMT
# Edit distance to buggy_program: 12

# Experiment performed on: 09/07/2024 - 14:06:25 GMT

# Same output for all test cases
