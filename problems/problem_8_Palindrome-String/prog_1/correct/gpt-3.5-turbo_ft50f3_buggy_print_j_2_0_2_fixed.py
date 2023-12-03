class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S) - 1
        while i < j:
            if S[i] != S[j]:
                return 0
            i += 1
            j -= 1
        return 1 if len(S) > 1 else 0


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Result cached on: 02/12/2023 - 09:02:09 GMT

# Experiment performed on: 02/12/2023 - 09:45:17 GMT

# Same output for all test cases
