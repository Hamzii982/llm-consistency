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


# Result cached on: 08/07/2024 - 11:18:36 GMT

# Experiment performed on: 10/07/2024 - 14:55:59 GMT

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
