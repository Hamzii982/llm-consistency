class Solution:
    def isPalindrome(self, S):
        for i in range(0, int(len(S) / 2)):
            if S[i] != S[len(S) - i - 1]:
                return int(0)
        return int(1)


# Driver Code Starts
if __name__ == "__main__":
    T = int(input())
    for i in range(T):
        S = input()
        ob = Solution()
        answer = ob.isPalindrome(S)
        print(answer)
# Driver Code Ends


# Result cached on: 29/01/2024 - 20:59:24 GMT
# Edit distance to buggy_program: 24

# Experiment performed on: 22/07/2024 - 12:59:30 GMT

# Initial program:
# class Solution:
#     def isPalindrome(self, S):
#         for i in range(0, int(len(S) / 2)):
#             if S[i] != S[len(S) - i - 1]:
#                 return int(0)
#         return int(1)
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
