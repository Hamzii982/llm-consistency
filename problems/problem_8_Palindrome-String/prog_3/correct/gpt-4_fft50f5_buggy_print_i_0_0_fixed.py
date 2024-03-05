class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            print(i)
            if S[i] != S[len(S) - i - 1]:
                return int(0)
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


# Result cached on: 04/03/2024 - 11:23:02 GMT
# Edit distance: 60

# Experiment performed on: 05/03/2024 - 16:00:59 GMT

# Same output for all test cases
