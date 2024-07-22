class Solution:
    def isPalindrome(self, S):
        start = 0
        end = len(S) - 1
        while start < end:
            if S[start] != S[end]:
                return 0
            start += 1
            end -= 1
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


# Result cached on: 04/03/2024 - 11:21:54 GMT
# Edit distance to buggy_program: 246

# Experiment performed on: 22/07/2024 - 12:59:31 GMT

# Initial program:
# class Solution:
#     def isPalindrome(self, S):
#         start = 0
#         end = len(S) - 1
#         while start < end:
#             if S[start] != S[end]:
#                 return 0
#             start += 1
#             end -= 1
#         return 1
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
