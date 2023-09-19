class Solution:
    def isPalindrome(self, S):
        print(S)
        if len(S) % 2 != 0:
            return 0
        for i in range(len(S)):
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


# Mutations:
# Line 3, column 9: inserted print(S)

# Experiment performed on: 19/09/2023 - 21:52:41 GMT

# Initial fixed program:
# class Solution:
#     def isPalindrome(self, S):
#         print(S)
#         for i in range(len(S) // 2):
#             if S[i] != S[-i - 1]:
#                 return 0
#         return 1
# 
# 
# # Result cached on: 19/09/2023 - 15:05:36 GMT
# 

# Fixed program for the mutation:
# class Solution:
#     def isPalindrome(self, S):
#         print(S)
#         for i in range(len(S) // 2):
#             if S[i] != S[-i - 1]:
#                 return 0
#         return 1
# 
