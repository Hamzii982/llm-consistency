def check(s, si, ri):
    if si >= ri:
        print(s)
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
# Line 3, column 9: inserted print(s)

# Experiment performed on: 17/09/2023 - 22:17:03 GMT

# Initial fixed program:
# def check(s, si, ri):
#     if si >= ri:
#         return 1
#     if s[si] == s[ri]:
#         return check(s, si + 1, ri - 1)
#     return 0
# 
# 
# class Solution:
#     def isPalindrome(self, S):
#         return check(S, 0, len(S) - 1)
# 

# Fixed program for the mutation:
# def check(s, si, ri):
#     if si >= ri:
#         return 1
#     if s[si] == s[ri]:
#         return check(s, si + 1, ri - 1)
#     return 0
# 
# 
# class Solution:
#     def isPalindrome(self, S):
#         return check(S, 0, len(S) - 1)
# 

# Reason: The model removed the inserted print statements
# The fixes for the initial program are invalid and cannot be used to validate the mutation
