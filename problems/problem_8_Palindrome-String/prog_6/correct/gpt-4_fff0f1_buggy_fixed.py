class Solution:
    def isPalindrome(self, S):
        start = 0
        end = len(S) - 1
        while start < end:
            if S[start] != S[end]:
                return 0
            start += 1
            end -= 1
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


# Result cached on: 09/02/2024 - 15:30:37 GMT

# Experiment performed on: 10/07/2024 - 14:38:35 GMT

# Same output for all test cases
