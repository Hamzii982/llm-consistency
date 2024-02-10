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
                return False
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


# Result cached on: 29/01/2024 - 20:59:08 GMT
# Edit distance: 11

# Experiment performed on: 09/02/2024 - 22:26:18 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
