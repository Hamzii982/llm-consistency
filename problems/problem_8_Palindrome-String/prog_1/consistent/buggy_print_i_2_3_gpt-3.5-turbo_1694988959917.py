class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S)
        while i < j:
            if S[i] == S[j]:
                i += 1
                j -= 1
            else:
                return False
            print(i)
        return True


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
# Line 11, column 13: inserted print(i)

# Experiment performed on: 17/09/2023 - 22:15:59 GMT

# Initial fixed program:
# class Solution:
#     def isPalindrome(self, S):
#         i = 0
#         j = len(S) - 1
#         while i < j:
#             if S[i] != S[j]:
#                 return False
#             i += 1
#             j -= 1
#         return True
# 

# Fixed program for the mutation:
# class Solution:
#     def isPalindrome(self, S):
#         i = 0
#         j = len(S) - 1
#         while i < j:
#             if S[i] != S[j]:
#                 return False
#             i += 1
#             j -= 1
#         return True
# 

# Reason: The model removed the inserted print statements
# The fixes for the initial program are invalid and cannot be used to validate the mutation
