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
            print(i)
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


# Result cached on: 15/07/2024 - 12:04:45 GMT

# Experiment performed on: 15/07/2024 - 14:11:13 GMT

# Same output for all test cases
