class Solution:
    def Reverse(self, s, e, S):
        S = list(S)
        while s < e:
            temp = S[s]
            S[s] = S[e]
            S[e] = temp
            s = s + 1
            e = e - 1
        return "".join(S)

    def isPalindrome(self, S):
        S = list(S)
        start = 0
        end = len(S) - 1
        rev = self.Reverse(start, end, S)
        if rev == "".join(S):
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


# Result cached on: 08/07/2024 - 11:15:08 GMT
# Edit distance to buggy_program: 42

# Experiment performed on: 09/07/2024 - 17:49:07 GMT

# Same output for all test cases
