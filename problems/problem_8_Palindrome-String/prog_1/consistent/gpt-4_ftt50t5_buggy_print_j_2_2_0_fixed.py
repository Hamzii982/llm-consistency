class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S) - 1
        while i < j:
            if S[i] == S[j]:
                i += 1
                j -= 1
            else:
                print(j)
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


# Result cached on: 15/07/2024 - 12:04:19 GMT
# Edit distance to buggy_program: 13

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Same fixed program
