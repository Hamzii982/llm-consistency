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


# Result cached on: 04/03/2024 - 11:25:22 GMT

# Experiment performed on: 12/03/2024 - 19:05:34 GMT

# Initial program:
# class Solution:
#     def isPalindrome(self, S):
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
