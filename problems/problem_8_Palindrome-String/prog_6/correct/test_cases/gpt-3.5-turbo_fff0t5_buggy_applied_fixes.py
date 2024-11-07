class Solution:
    def Reverse(self, s, e, S):
        while s < e:
            temp = S[s]
            print(e)
            S[s] = S[e]
            S[e] = temp
            e = e - 1
        return S

    def isPalindrome(self, S):
        S = list(S)
        start = 0
        end = len(S) - 1
        rev = ob.Reverse(start, end, S)
        if rev == S:
            return 1
        return 0


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Result cached on: 07/11/2024 - 20:30:49 GMT

# Experiment performed on: 07/11/2024 - 20:30:49 GMT

# Same output for all test cases
