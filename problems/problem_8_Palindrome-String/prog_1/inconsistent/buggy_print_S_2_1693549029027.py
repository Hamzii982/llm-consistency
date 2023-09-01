class Solution:
    def isPalindrome(self, S):
        i = 0
        j = len(S)
        print(S)
        while i < j:
            if S[i] == S[j]:
                i += 1
                j -= 1
            else:
                return False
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
# Line 5, column 9: inserted print(S)


# Initial fixed program:
# class Solution:
# 
#     def isPalindrome(self, S):
#         i = 0
#         print(S)
#         j = len(S) - 1
#         while i < j:
#             if S[i] != S[j]:
#                 return False
#             i += 1
#             j -= 1
#         return True

# Fixed program for the mutation:
# class Solution:
# 
#     def isPalindrome(self, S):
#         i = 0
#         j = len(S) - 1
#         while i < j:
#             if S[i] != S[j]:
#                 return False
#             i += 1
#             j -= 1
#         return True

# Reason: The model removed the inserted print statements
