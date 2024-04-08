class Solution:
    def isPalindrome(self, S):
        for i in range(len(S) // 2):
            print(i)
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


# Result cached on: 09/02/2024 - 15:35:51 GMT
# Edit distance: 49

# Experiment performed on: 08/04/2024 - 12:17:55 GMT

# Same output for all test cases
