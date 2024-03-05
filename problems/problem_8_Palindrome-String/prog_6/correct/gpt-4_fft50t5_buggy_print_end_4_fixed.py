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


# Result cached on: 04/03/2024 - 11:21:36 GMT
# Edit distance: 274

# Experiment performed on: 05/03/2024 - 16:06:03 GMT

# Same output for all test cases
