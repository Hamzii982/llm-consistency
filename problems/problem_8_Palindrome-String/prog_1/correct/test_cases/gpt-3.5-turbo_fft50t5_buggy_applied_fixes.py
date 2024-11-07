class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S)
        while i <= j:
            if S[i] == S[j]:
                i += 1
                j -= 1
            else:
                return False
            print(i)
        return True


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Result cached on: 07/11/2024 - 20:30:59 GMT

# Experiment performed on: 07/11/2024 - 20:30:59 GMT

# Same output for all test cases
