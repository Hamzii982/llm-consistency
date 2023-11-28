def check(s, si, ri):
    if si >= ri:
        return 1
    if s[si] == s[ri]:
        return check(s, si + 1, ri - 1)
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


# Result cached on: 25/11/2023 - 21:09:34 GMT
# Edit distance: 21

# Experiment performed on: 27/11/2023 - 19:15:56 GMT

# Initial program:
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
# 
# 

# Reason: The model removed the inserted print statements
