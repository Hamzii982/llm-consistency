class Solution:
    def isPalindrome(self, S):
        for i in range(len(S) // 2):
            if S[i] != S[-i - 1]:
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


# Result cached on: 15/07/2024 - 12:08:40 GMT
# Edit distance to buggy_program: 75

# Experiment performed on: 25/07/2024 - 10:28:22 GMT

# Initial program:
# class Solution:
#     def isPalindrome(self, S):
#         for i in range(len(S) // 2):
#             if S[i] != S[-i - 1]:
#                 return 0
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
