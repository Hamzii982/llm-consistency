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


# Result cached on: 09/02/2024 - 15:32:06 GMT
# Edit distance to buggy_program: 243

# Experiment performed on: 25/07/2024 - 10:28:21 GMT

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
