class Solution:
    def isPalindrome(self, S):
        if len(S) % 2 != 0:
            print(S)
            return 0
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


# Result cached on: 07/11/2024 - 20:30:50 GMT

# Experiment performed on: 07/11/2024 - 20:30:50 GMT

# Same output for all test cases
