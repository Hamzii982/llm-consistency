class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S) - 1
        while i < j:
            if S[i] != S[j]:
                return False
            i += 1
            j -= 1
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


# Result cached on: 29/01/2024 - 20:59:12 GMT

# Experiment performed on: 10/07/2024 - 14:55:59 GMT

# Initial fixed program cannot be determined (the transformation cannot be applied)
