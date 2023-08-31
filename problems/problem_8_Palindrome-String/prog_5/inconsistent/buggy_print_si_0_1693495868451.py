def check(s, si, ri):
    print(si)
    if si >= ri:
        return 1
    if s[si] == s[ri]:
        check(s, si + 1, ri - 1)
    return 0


class Solution:
    def isPalindrome(self, S):
        return check(S, 0, len(S) - 1)


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Mutations:
# Line 2, column 5: inserted print(si)


# Initial fixed program:
# class Solution:
#     print(si)
# 
#     def isPalindrome(self, S):
#         return check(S, 0, len(S) - 1)

# Fixed program for the mutation:
# class Solution:
# 
#     def isPalindrome(self, S):
#         return check(S, 0, len(S) - 1)

# Reason: The model removed the inserted print statements
