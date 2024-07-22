class Solution:
    def isPalindrome(self, S):
        def check(s, si, ri):
            if si >= ri:
                return 1
            if s[si] == s[ri]:
                return check(s, si + 1, ri - 1)
            return 0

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


# Result cached on: 08/02/2024 - 11:32:02 GMT
# Edit distance to buggy_program: 143

# Experiment performed on: 22/07/2024 - 12:59:30 GMT

# Initial program:
# class Solution:
#     def isPalindrome(self, S):
#         def check(s, si, ri):
#             if si >= ri:
#                 return 1
#             if s[si] == s[ri]:
#                 return check(s, si + 1, ri - 1)
#             return 0
# 
#         return check(S, 0, len(S) - 1)
# 
# 
# # Driver Code Starts
# if __name__ == "__main__":
#     T = int(input())
#     for i in range(T):
#         S = input()
#         ob = Solution()
#         answer = ob.isPalindrome(S)
#         print(answer)
# # Driver Code Ends
# 

# Reason: The model removed the inserted print statements
